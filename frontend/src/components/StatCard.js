import React from 'react';

function StatCard({ title, value, icon, trend, color }) {
  const colorClasses = {
    blue: 'from-blue-600 to-blue-700',
    purple: 'from-purple-600 to-purple-700',
    green: 'from-green-600 to-green-700',
    orange: 'from-orange-600 to-orange-700',
  };

  return (
    <div className={`bg-gradient-to-br ${colorClasses[color]} rounded-lg p-6 border border-opacity-30 border-white`}>
      <div className="flex items-start justify-between">
        <div>
          <p className="text-white text-opacity-80 text-sm font-medium mb-2">{title}</p>
          <h3 className="text-3xl font-bold text-white">{value}</h3>
          {trend && (
            <p className="text-green-200 text-xs font-medium mt-2">{trend} from last month</p>
          )}
        </div>
        <div className="p-3 bg-white bg-opacity-20 rounded-lg text-white">
          {icon}
        </div>
      </div>
    </div>
  );
}

export default StatCard;
