import React, { useState } from 'react';
import { Trash2, Plus, Bell } from 'lucide-react';

function Alerts() {
  const [alerts, setAlerts] = useState([
    {
      id: 1,
      project: 'Pixel Apes NFT',
      type: 'Email',
      trigger: 'When mint goes live',
      active: true,
      created: '2025-12-10',
    },
    {
      id: 2,
      project: 'Solana Surfers',
      type: 'SMS',
      trigger: 'When mint goes live',
      active: true,
      created: '2025-12-09',
    },
    {
      id: 3,
      project: 'Polygon Punks',
      type: 'Email',
      trigger: 'Price change',
      active: false,
      created: '2025-12-08',
    },
  ]);

  const [showNewAlert, setShowNewAlert] = useState(false);

  const deleteAlert = (id) => {
    setAlerts(alerts.filter(alert => alert.id !== id));
  };

  const toggleAlert = (id) => {
    setAlerts(alerts.map(alert =>
      alert.id === id ? { ...alert, active: !alert.active } : alert
    ));
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Alerts</h1>
          <p className="text-slate-400">Manage your NFT minting notifications</p>
        </div>
        <button
          onClick={() => setShowNewAlert(!showNewAlert)}
          className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition"
        >
          <Plus size={20} />
          New Alert
        </button>
      </div>

      {/* New Alert Form */}
      {showNewAlert && (
        <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
          <h3 className="text-lg font-bold text-white mb-4">Create New Alert</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-slate-300 mb-2">Project</label>
              <input
                type="text"
                placeholder="Select project..."
                className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white placeholder-slate-400 focus:outline-none focus:border-blue-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-300 mb-2">Alert Type</label>
              <select className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500">
                <option value="email">Email</option>
                <option value="sms">SMS</option>
                <option value="webhook">Webhook</option>
                <option value="in_app">In-App</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-300 mb-2">Trigger</label>
              <select className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500">
                <option value="live">When mint goes live</option>
                <option value="price">Price change</option>
                <option value="whitelist">Whitelist opens</option>
              </select>
            </div>
            <div className="flex items-end gap-2">
              <button className="flex-1 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition">
                Create Alert
              </button>
              <button
                onClick={() => setShowNewAlert(false)}
                className="flex-1 px-4 py-2 bg-slate-700 hover:bg-slate-600 text-white rounded-lg transition"
              >
                Cancel
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Alerts List */}
      <div className="space-y-3">
        {alerts.length === 0 ? (
          <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-12 text-center">
            <Bell className="mx-auto mb-4 text-slate-500" size={48} />
            <p className="text-slate-400">No alerts yet. Create one to get started!</p>
          </div>
        ) : (
          alerts.map((alert) => (
            <div
              key={alert.id}
              className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-4 flex items-center justify-between hover:border-blue-500 transition"
            >
              <div className="flex items-center gap-4 flex-1">
                <input
                  type="checkbox"
                  checked={alert.active}
                  onChange={() => toggleAlert(alert.id)}
                  className="w-5 h-5 rounded border-slate-600 text-blue-600 focus:ring-blue-500"
                />
                <div className="flex-1">
                  <h4 className="font-bold text-white">{alert.project}</h4>
                  <p className="text-sm text-slate-400">
                    {alert.type} • {alert.trigger}
                  </p>
                  <p className="text-xs text-slate-500 mt-1">Created {alert.created}</p>
                </div>
              </div>

              <div className="flex items-center gap-3">
                <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                  alert.active
                    ? 'bg-green-500 text-white'
                    : 'bg-slate-700 text-slate-300'
                }`}>
                  {alert.active ? 'Active' : 'Inactive'}
                </span>
                <button
                  onClick={() => deleteAlert(alert.id)}
                  className="p-2 hover:bg-slate-700 rounded-lg transition text-red-400 hover:text-red-300"
                >
                  <Trash2 size={18} />
                </button>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Alert Settings */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
        <h3 className="text-lg font-bold text-white mb-4">Alert Preferences</h3>
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <p className="font-medium text-white">Email Notifications</p>
              <p className="text-sm text-slate-400">Receive alerts via email</p>
            </div>
            <input type="checkbox" defaultChecked className="w-5 h-5" />
          </div>
          <div className="flex items-center justify-between">
            <div>
              <p className="font-medium text-white">SMS Notifications</p>
              <p className="text-sm text-slate-400">Receive alerts via SMS</p>
            </div>
            <input type="checkbox" className="w-5 h-5" />
          </div>
          <div className="flex items-center justify-between">
            <div>
              <p className="font-medium text-white">In-App Notifications</p>
              <p className="text-sm text-slate-400">Receive alerts in the app</p>
            </div>
            <input type="checkbox" defaultChecked className="w-5 h-5" />
          </div>
        </div>
      </div>
    </div>
  );
}

export default Alerts;
