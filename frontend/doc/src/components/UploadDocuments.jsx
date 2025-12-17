import React, { useState, useEffect } from 'react';
import { Upload, CheckCircle, X, FileText, Trash2 } from 'lucide-react';
import { documentAPI, authAPI } from '../services/api';

const UploadDocuments = () => {
  const [patients, setPatients] = useState([]);
  const [selectedPatient, setSelectedPatient] = useState('');
  const [documentType, setDocumentType] = useState('');
  const [description, setDescription] = useState('');
  const [file, setFile] = useState(null);

  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState('');
  const [dragActive, setDragActive] = useState(false);

  const documentTypes = [
    'ECG',
    'X-Ray',
    'Blood Test',
    'MRI Scan',
    'CT Scan',
    'Ultrasound',
    'Prescription',
    'Lab Report',
    'Other',
  ];

  useEffect(() => {
    const loadPatients = async () => {
      try {
        const res = await authAPI.getPatients();
        setPatients(res.data);
      } catch (err) {
        console.error(err);
        setError('Failed to load patients');
      }
    };

    loadPatients();
  }, []);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFile(e.dataTransfer.files[0]);
    }
  };

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  };

  const handleFile = (selectedFile) => {
    const allowedTypes = [
      'application/pdf',
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document', // .docx
      'application/msword', // .doc (older)
    ];

    if (!allowedTypes.includes(selectedFile.type)) {
      setError('Only PDF and Word documents (.docx, .doc) are allowed');
      return;
    }

    if (selectedFile.size > 10 * 1024 * 1024) { // Optional: limit to 10MB
      setError('File size must be less than 10MB');
      return;
    }

    setFile(selectedFile);
    setError('');
  };

  const removeFile = () => {
    setFile(null);
    // Reset the hidden input
    const input = document.getElementById('file-input');
    if (input) input.value = '';
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!file || !selectedPatient || !documentType) {
      setError('Patient, document type, and file are required');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const formData = new FormData();
      formData.append('file', file);
      formData.append('patient_id', selectedPatient);
      formData.append('document_type', documentType);
      formData.append('description', description);

      await documentAPI.upload(formData);

      setSuccess(true);
      setFile(null);
      setSelectedPatient('');
      setDocumentType('');
      setDescription('');
      removeFile();

      setTimeout(() => setSuccess(false), 3000);
    } catch (err) {
      console.error(err);
      setError('Upload failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white shadow rounded-lg p-6 max-w-2xl mx-auto">
      <h2 className="text-2xl font-semibold mb-6">Upload Medical Document</h2>

      {success && (
        <div className="flex items-center text-green-600 bg-green-50 p-4 rounded-lg mb-6">
          <CheckCircle className="mr-3 flex-shrink-0" size={24} />
          <span className="font-medium">Document uploaded successfully!</span>
        </div>
      )}

      {error && (
        <div className="flex justify-between items-center text-red-600 bg-red-50 p-4 rounded-lg mb-6">
          <span>{error}</span>
          <button onClick={() => setError('')} className="hover:bg-red-200 rounded p-1">
            <X size={18} />
          </button>
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Patient Select */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Patient <span className="text-red-500">*</span>
          </label>
          <select
            required
            value={selectedPatient}
            onChange={(e) => setSelectedPatient(e.target.value)}
            className="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
          >
            <option value="">Select a patient</option>
            {patients.map((p) => (
              <option key={p.id} value={p.id}>
                {p.first_name} {p.last_name}
              </option>
            ))}
          </select>
        </div>

        {/* Document Type Select */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Document Type <span className="text-red-500">*</span>
          </label>
          <select
            required
            value={documentType}
            onChange={(e) => setDocumentType(e.target.value)}
            className="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
          >
            <option value="">Select document type</option>
            {documentTypes.map((t) => (
              <option key={t} value={t}>{t}</option>
            ))}
          </select>
        </div>

        {/* Description */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Description / Notes (optional)
          </label>
          <textarea
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Add any relevant notes about this document..."
            className="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
            rows={4}
          />
        </div>

        {/* File Upload Area */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Document File <span className="text-red-500">*</span>
          </label>

          {!file ? (
            <div
              onDragEnter={handleDrag}
              onDragLeave={handleDrag}
              onDragOver={handleDrag}
              onDrop={handleDrop}
              className={`border-2 border-dashed rounded-lg p-8 text-center transition-colors ${
                dragActive
                  ? 'border-indigo-500 bg-indigo-50'
                  : 'border-gray-300 hover:border-gray-400 bg-gray-50'
              }`}
            >
              <Upload className="mx-auto text-gray-400 mb-4" size={48} />
              <p className="text-gray-600 mb-2">
                Drag & drop your file here, or click to browse
              </p>
              <p className="text-sm text-gray-500">
                Only <strong>PDF</strong> and <strong>Word (.docx)</strong> files accepted
              </p>
              <input
                id="file-input"
                type="file"
                accept=".pdf,.docx,.doc,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                onChange={handleFileChange}
                className="hidden"
              />
              <button
                type="button"
                onClick={() => document.getElementById('file-input').click()}
                className="mt-4 px-6 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition"
              >
                Choose File
              </button>
            </div>
          ) : (
            <div className="border border-gray-300 rounded-lg p-4 bg-gray-50">
              <div className="flex items-center justify-between">
                <div className="flex items-center">
                  <FileText className="text-indigo-600 mr-3" size={40} />
                  <div>
                    <p className="font-medium text-gray-900">{file.name}</p>
                    <p className="text-sm text-gray-500">
                      {(file.size / 1024 / 1024).toFixed(2)} MB
                    </p>
                  </div>
                </div>
                <button
                  type="button"
                  onClick={removeFile}
                  className="text-red-600 hover:text-red-800 p-2 rounded hover:bg-red-50 transition"
                >
                  <Trash2 size={20} />
                </button>
              </div>
            </div>
          )}
        </div>

        {/* Submit Button */}
        <button
          type="submit"
          disabled={loading || !file}
          className="w-full bg-indigo-600 text-white py-4 rounded-lg font-medium flex justify-center items-center hover:bg-indigo-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition"
        >
          <Upload className="mr-2" size={20} />
          {loading ? 'Uploading...' : 'Upload Document'}
        </button>
      </form>
    </div>
  );
};

export default UploadDocuments;