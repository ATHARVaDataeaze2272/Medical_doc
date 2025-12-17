import React, { useState } from 'react';
import { useAuth } from '../contexts/AuthContext';
import { useNavigate } from 'react-router-dom';
import { Upload, FileText, LogOut, User } from 'lucide-react';
import UploadDocument from './UploadDocuments';
import ViewDocuments from './ViewDocuments';

const Dashboard = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('upload');

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
          <h1 className="text-xl font-semibold text-gray-800">
            Medical Document System
          </h1>

          <div className="flex items-center space-x-6">
            <div className="flex items-center space-x-2 text-gray-700">
              <User size={18} />
              <div className="text-sm">
                <div>{user?.first_name} {user?.last_name}</div>
                <div className="text-xs text-gray-500">
                  {user?.is_doctor ? 'Doctor' : 'Patient'}
                </div>
              </div>
            </div>

            <button
              onClick={handleLogout}
              className="flex items-center space-x-2 text-red-600 hover:text-red-700"
            >
              <LogOut size={18} />
              <span>Logout</span>
            </button>
          </div>
        </div>
      </header>

      {/* Tabs */}
      <div className="max-w-7xl mx-auto px-6 mt-6">
        <div className="border-b border-gray-200">
          <nav className="flex space-x-8">
            <button
              onClick={() => setActiveTab('upload')}
              className={`py-4 px-1 border-b-2 text-sm font-medium flex items-center space-x-2 ${
                activeTab === 'upload'
                  ? 'border-indigo-500 text-indigo-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700'
              }`}
            >
              <Upload size={16} />
              <span>Upload Document</span>
            </button>

            <button
              onClick={() => setActiveTab('view')}
              className={`py-4 px-1 border-b-2 text-sm font-medium flex items-center space-x-2 ${
                activeTab === 'view'
                  ? 'border-indigo-500 text-indigo-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700'
              }`}
            >
              <FileText size={16} />
              <span>View Documents</span>
            </button>
          </nav>
        </div>

        {/* Content */}
        <div className="mt-6">
          {activeTab === 'upload' && <UploadDocument />}
          {activeTab === 'view' && <ViewDocuments />}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
