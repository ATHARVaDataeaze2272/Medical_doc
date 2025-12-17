import React, { useEffect, useState } from 'react';
import { documentAPI } from '../services/api';

const ViewDocuments = () => {
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const loadDocuments = async () => {
      try {
        const res = await documentAPI.list();
        setDocuments(res.data.documents);
      } catch (err) {
        console.error(err);
        setError('Failed to load documents');
      } finally {
        setLoading(false);
      }
    };

    loadDocuments();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div className="text-red-600">{error}</div>;

  return (
    <div className="bg-white shadow rounded-lg p-6">
      <h2 className="text-lg font-semibold mb-4">Uploaded Documents</h2>

      {documents.length === 0 ? (
        <p>No documents uploaded</p>
      ) : (
        <table className="w-full text-sm border">
          <thead className="border-b bg-gray-50">
            <tr>
              <th className="text-left py-2 px-3">File Name</th>
              <th className="text-left px-3">Patient</th>
              <th className="text-left px-3">Uploaded By (Doctor)</th>
              <th className="text-left px-3">Uploaded On</th>
            </tr>
          </thead>

          <tbody>
            {documents.map((doc) => (
              <tr key={doc.id} className="border-b">
                <td className="py-2 px-3">
                  {doc.original_filename}
                </td>
                <td className="px-3">
                  {doc.patient_name}
                </td>
                <td className="px-3">
                  {doc.uploaded_by_name}
                </td>
                <td className="px-3">
                  {new Date(doc.created_at).toLocaleString()}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
};

export default ViewDocuments;
