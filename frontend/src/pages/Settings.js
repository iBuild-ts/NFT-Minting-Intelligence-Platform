import React, { useState } from 'react';
import { Save, Eye, EyeOff } from 'lucide-react';

function Settings() {
  const [showPassword, setShowPassword] = useState(false);
  const [settings, setSettings] = useState({
    username: 'demo_user',
    email: 'demo@nftintelligence.io',
    fullName: 'Demo User',
    preferredBlockchains: ['ethereum', 'solana'],
    priceMin: 0.1,
    priceMax: 5.0,
    preferredThemes: ['art', 'gaming'],
    emailNotifications: true,
    smsNotifications: false,
    phoneNumber: '',
    walletAddress: '',
  });

  const handleChange = (field, value) => {
    setSettings({ ...settings, [field]: value });
  };

  const handleBlockchainToggle = (blockchain) => {
    const updated = settings.preferredBlockchains.includes(blockchain)
      ? settings.preferredBlockchains.filter(b => b !== blockchain)
      : [...settings.preferredBlockchains, blockchain];
    setSettings({ ...settings, preferredBlockchains: updated });
  };

  const handleThemeToggle = (theme) => {
    const updated = settings.preferredThemes.includes(theme)
      ? settings.preferredThemes.filter(t => t !== theme)
      : [...settings.preferredThemes, theme];
    setSettings({ ...settings, preferredThemes: updated });
  };

  return (
    <div className="space-y-6 max-w-4xl">
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Settings</h1>
        <p className="text-slate-400">Manage your account and preferences</p>
      </div>

      {/* Profile Settings */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
        <h3 className="text-lg font-bold text-white mb-6">Profile Settings</h3>
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">Username</label>
            <input
              type="text"
              value={settings.username}
              onChange={(e) => handleChange('username', e.target.value)}
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">Email</label>
            <input
              type="email"
              value={settings.email}
              onChange={(e) => handleChange('email', e.target.value)}
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">Full Name</label>
            <input
              type="text"
              value={settings.fullName}
              onChange={(e) => handleChange('fullName', e.target.value)}
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">Password</label>
            <div className="relative">
              <input
                type={showPassword ? 'text' : 'password'}
                placeholder="••••••••"
                className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
              />
              <button
                onClick={() => setShowPassword(!showPassword)}
                className="absolute right-3 top-2.5 text-slate-400 hover:text-slate-300"
              >
                {showPassword ? <EyeOff size={20} /> : <Eye size={20} />}
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Preferences */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
        <h3 className="text-lg font-bold text-white mb-6">Preferences</h3>
        
        <div className="space-y-6">
          {/* Blockchains */}
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-3">Preferred Blockchains</label>
            <div className="flex flex-wrap gap-3">
              {['ethereum', 'solana', 'polygon', 'arbitrum', 'optimism'].map((blockchain) => (
                <button
                  key={blockchain}
                  onClick={() => handleBlockchainToggle(blockchain)}
                  className={`px-4 py-2 rounded-lg font-medium transition ${
                    settings.preferredBlockchains.includes(blockchain)
                      ? 'bg-blue-600 text-white'
                      : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
                  }`}
                >
                  {blockchain.charAt(0).toUpperCase() + blockchain.slice(1)}
                </button>
              ))}
            </div>
          </div>

          {/* Themes */}
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-3">Preferred Themes</label>
            <div className="flex flex-wrap gap-3">
              {['art', 'gaming', 'music', 'collectibles', 'metaverse'].map((theme) => (
                <button
                  key={theme}
                  onClick={() => handleThemeToggle(theme)}
                  className={`px-4 py-2 rounded-lg font-medium transition ${
                    settings.preferredThemes.includes(theme)
                      ? 'bg-purple-600 text-white'
                      : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
                  }`}
                >
                  {theme.charAt(0).toUpperCase() + theme.slice(1)}
                </button>
              ))}
            </div>
          </div>

          {/* Price Range */}
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-3">Price Range</label>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="text-xs text-slate-400 mb-1 block">Min Price</label>
                <input
                  type="number"
                  value={settings.priceMin}
                  onChange={(e) => handleChange('priceMin', parseFloat(e.target.value))}
                  className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
                />
              </div>
              <div>
                <label className="text-xs text-slate-400 mb-1 block">Max Price</label>
                <input
                  type="number"
                  value={settings.priceMax}
                  onChange={(e) => handleChange('priceMax', parseFloat(e.target.value))}
                  className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
                />
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Notifications */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
        <h3 className="text-lg font-bold text-white mb-6">Notification Settings</h3>
        
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <p className="font-medium text-white">Email Notifications</p>
              <p className="text-sm text-slate-400">Receive alerts via email</p>
            </div>
            <input
              type="checkbox"
              checked={settings.emailNotifications}
              onChange={(e) => handleChange('emailNotifications', e.target.checked)}
              className="w-5 h-5 rounded border-slate-600 text-blue-600"
            />
          </div>

          <div className="flex items-center justify-between">
            <div>
              <p className="font-medium text-white">SMS Notifications</p>
              <p className="text-sm text-slate-400">Receive alerts via SMS</p>
            </div>
            <input
              type="checkbox"
              checked={settings.smsNotifications}
              onChange={(e) => handleChange('smsNotifications', e.target.checked)}
              className="w-5 h-5 rounded border-slate-600 text-blue-600"
            />
          </div>

          {settings.smsNotifications && (
            <div>
              <label className="block text-sm font-medium text-slate-300 mb-2">Phone Number</label>
              <input
                type="tel"
                value={settings.phoneNumber}
                onChange={(e) => handleChange('phoneNumber', e.target.value)}
                placeholder="+1 (555) 000-0000"
                className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
              />
            </div>
          )}
        </div>
      </div>

      {/* Wallet Integration */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
        <h3 className="text-lg font-bold text-white mb-6">Wallet Integration</h3>
        
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-2">Wallet Address</label>
            <input
              type="text"
              value={settings.walletAddress}
              onChange={(e) => handleChange('walletAddress', e.target.value)}
              placeholder="0x..."
              className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
            />
          </div>

          <button className="w-full px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition">
            Connect Wallet
          </button>
        </div>
      </div>

      {/* Save Button */}
      <div className="flex gap-3">
        <button className="flex items-center gap-2 px-6 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition">
          <Save size={20} />
          Save Changes
        </button>
        <button className="px-6 py-2 bg-slate-700 hover:bg-slate-600 text-white rounded-lg transition">
          Cancel
        </button>
      </div>
    </div>
  );
}

export default Settings;
