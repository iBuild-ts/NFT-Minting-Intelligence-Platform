import React from 'react';
import { Clock, TrendingUp, AlertCircle } from 'lucide-react';

function MintCard({ mint }) {
  const daysUntilMint = Math.ceil((mint.mintDate - new Date()) / (1000 * 60 * 60 * 24));
  
  const getHypeColor = (score) => {
    if (score >= 80) return 'text-green-400';
    if (score >= 60) return 'text-yellow-400';
    return 'text-red-400';
  };

  const getBlockchainColor = (blockchain) => {
    const colors = {
      ethereum: 'bg-blue-500',
      solana: 'bg-purple-500',
      polygon: 'bg-pink-500',
      arbitrum: 'bg-blue-600',
      optimism: 'bg-red-500',
    };
    return colors[blockchain] || 'bg-gray-500';
  };

  return (
    <div className="bg-gradient-to-br from-slate-700 to-slate-800 rounded-lg border border-slate-600 p-4 hover:border-blue-500 transition">
      <div className="flex items-start justify-between mb-3">
        <div className="flex items-center gap-3">
          <div className="text-3xl">{mint.image}</div>
          <div>
            <h3 className="font-bold text-white text-sm">{mint.projectName}</h3>
            <span className={`text-xs px-2 py-1 rounded-full ${getBlockchainColor(mint.blockchain)} text-white`}>
              {mint.blockchain.toUpperCase()}
            </span>
          </div>
        </div>
      </div>

      <div className="space-y-2 mb-4">
        <div className="flex items-center justify-between">
          <span className="text-xs text-slate-400">Mint Price</span>
          <span className="text-sm font-bold text-white">{mint.mintPrice}</span>
        </div>
        <div className="flex items-center justify-between">
          <span className="text-xs text-slate-400">Hype Score</span>
          <span className={`text-sm font-bold ${getHypeColor(mint.hypScore)}`}>
            {mint.hypScore}%
          </span>
        </div>
        <div className="flex items-center justify-between">
          <span className="text-xs text-slate-400">Launches In</span>
          <span className="text-sm font-bold text-white">{daysUntilMint} days</span>
        </div>
      </div>

      <div className="flex gap-2">
        <button className="flex-1 bg-blue-600 hover:bg-blue-700 text-white text-xs font-medium py-2 rounded transition">
          Set Alert
        </button>
        <button className="flex-1 bg-slate-600 hover:bg-slate-500 text-white text-xs font-medium py-2 rounded transition">
          Details
        </button>
      </div>
    </div>
  );
}

export default MintCard;
