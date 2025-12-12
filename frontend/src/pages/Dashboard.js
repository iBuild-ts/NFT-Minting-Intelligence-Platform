import React, { useState, useEffect } from 'react';
import { TrendingUp, Zap, AlertCircle, BarChart3 } from 'lucide-react';
import MintCard from '../components/MintCard';
import StatCard from '../components/StatCard';

function Dashboard() {
  const [mints, setMints] = useState([]);
  const [stats, setStats] = useState({
    totalMints: 0,
    upcomingMints: 0,
    activeMints: 0,
    averageHype: 0,
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        // Fetch from API
        // const response = await fetch('http://localhost:5000/api/mints');
        // const data = await response.json();
        
        // Mock data for demo
        setMints([
          {
            id: '1',
            projectName: 'Pixel Apes NFT',
            blockchain: 'ethereum',
            mintDate: new Date(Date.now() + 3 * 24 * 60 * 60 * 1000),
            mintPrice: 0.5,
            hypScore: 78,
            status: 'upcoming',
            image: '🎨',
          },
          {
            id: '2',
            projectName: 'Solana Surfers',
            blockchain: 'solana',
            mintDate: new Date(Date.now() + 7 * 24 * 60 * 60 * 1000),
            mintPrice: 0.1,
            hypScore: 85,
            status: 'upcoming',
            image: '🏄',
          },
          {
            id: '3',
            projectName: 'Polygon Punks',
            blockchain: 'polygon',
            mintDate: new Date(Date.now() + 1 * 24 * 60 * 60 * 1000),
            mintPrice: 25,
            hypScore: 62,
            status: 'upcoming',
            image: '🤖',
          },
        ]);

        setStats({
          totalMints: 1247,
          upcomingMints: 342,
          activeMints: 28,
          averageHype: 72,
        });
      } catch (error) {
        console.error('Error fetching data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Dashboard</h1>
        <p className="text-slate-400">Welcome back! Here's your NFT minting overview.</p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard
          title="Total Mints"
          value={stats.totalMints}
          icon={<Zap size={24} />}
          trend="+12%"
          color="blue"
        />
        <StatCard
          title="Upcoming"
          value={stats.upcomingMints}
          icon={<TrendingUp size={24} />}
          trend="+8%"
          color="purple"
        />
        <StatCard
          title="Active Now"
          value={stats.activeMints}
          icon={<AlertCircle size={24} />}
          trend="+5%"
          color="green"
        />
        <StatCard
          title="Avg Hype Score"
          value={`${stats.averageHype}%`}
          icon={<BarChart3 size={24} />}
          trend="+3%"
          color="orange"
        />
      </div>

      {/* Trending Mints */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
        <div className="flex items-center justify-between mb-6">
          <h2 className="text-xl font-bold text-white">Trending Mints</h2>
          <button className="text-blue-400 hover:text-blue-300 text-sm font-medium">
            View All →
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {mints.map((mint) => (
            <MintCard key={mint.id} mint={mint} />
          ))}
        </div>
      </div>

      {/* Recent Activity */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
          <h3 className="text-lg font-bold text-white mb-4">Recent Activity</h3>
          <div className="space-y-3">
            {[1, 2, 3, 4, 5].map((i) => (
              <div key={i} className="flex items-center justify-between p-3 bg-slate-700 bg-opacity-30 rounded-lg">
                <div className="flex items-center gap-3">
                  <div className="w-2 h-2 bg-green-500 rounded-full"></div>
                  <span className="text-sm text-slate-300">New mint added: Project #{i}</span>
                </div>
                <span className="text-xs text-slate-500">{i}h ago</span>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
          <h3 className="text-lg font-bold text-white mb-4">Quick Stats</h3>
          <div className="space-y-4">
            <div>
              <div className="flex justify-between mb-2">
                <span className="text-sm text-slate-400">Ethereum</span>
                <span className="text-sm font-medium text-white">45%</span>
              </div>
              <div className="w-full bg-slate-700 rounded-full h-2">
                <div className="bg-blue-500 h-2 rounded-full" style={{ width: '45%' }}></div>
              </div>
            </div>
            <div>
              <div className="flex justify-between mb-2">
                <span className="text-sm text-slate-400">Solana</span>
                <span className="text-sm font-medium text-white">35%</span>
              </div>
              <div className="w-full bg-slate-700 rounded-full h-2">
                <div className="bg-purple-500 h-2 rounded-full" style={{ width: '35%' }}></div>
              </div>
            </div>
            <div>
              <div className="flex justify-between mb-2">
                <span className="text-sm text-slate-400">Polygon</span>
                <span className="text-sm font-medium text-white">20%</span>
              </div>
              <div className="w-full bg-slate-700 rounded-full h-2">
                <div className="bg-green-500 h-2 rounded-full" style={{ width: '20%' }}></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
