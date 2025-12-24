'use client';

import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';

interface TenFrameProps {
  initialCount?: number;
  maxCount?: number;
  onCountChange?: (count: number) => void;
  interactive?: boolean;
  color?: string;
}

export default function TenFrame({
  initialCount = 0,
  maxCount = 10,
  onCountChange,
  interactive = true,
  color = '#6366f1',
}: TenFrameProps) {
  const [filledCells, setFilledCells] = useState<boolean[]>(
    Array(10).fill(false).map((_, i) => i < initialCount)
  );

  const count = filledCells.filter(Boolean).length;

  useEffect(() => {
    onCountChange?.(count);
  }, [count, onCountChange]);

  const handleCellClick = (index: number) => {
    if (!interactive) return;

    const newFilledCells = [...filledCells];
    
    if (newFilledCells[index]) {
      // Remove counter from this cell and shift others down
      newFilledCells[index] = false;
      // Compact the array
      const compacted = newFilledCells.filter(Boolean);
      setFilledCells([
        ...compacted,
        ...Array(10 - compacted.length).fill(false),
      ]);
    } else {
      // Add counter to first empty cell
      const firstEmpty = newFilledCells.findIndex((filled) => !filled);
      if (firstEmpty !== -1 && count < maxCount) {
        newFilledCells[firstEmpty] = true;
        setFilledCells(newFilledCells);
      }
    }
  };

  const addCounter = () => {
    if (count >= maxCount) return;
    const newFilledCells = [...filledCells];
    const firstEmpty = newFilledCells.findIndex((filled) => !filled);
    if (firstEmpty !== -1) {
      newFilledCells[firstEmpty] = true;
      setFilledCells(newFilledCells);
    }
  };

  const removeCounter = () => {
    if (count === 0) return;
    const newFilledCells = [...filledCells];
    const lastFilled = newFilledCells.lastIndexOf(true);
    if (lastFilled !== -1) {
      newFilledCells[lastFilled] = false;
      setFilledCells(newFilledCells);
    }
  };

  const reset = () => {
    setFilledCells(Array(10).fill(false));
  };

  return (
    <div className="flex flex-col items-center space-y-4">
      {/* Ten Frame Grid */}
      <div className="bg-white border-4 border-gray-800 rounded-lg p-4 shadow-lg">
        <div className="grid grid-cols-5 gap-2">
          {filledCells.map((filled, index) => (
            <motion.div
              key={index}
              onClick={() => handleCellClick(index)}
              className={`
                w-14 h-14 sm:w-16 sm:h-16 border-2 border-gray-400 rounded-lg
                flex items-center justify-center
                ${interactive ? 'cursor-pointer' : 'cursor-default'}
                ${filled ? 'shadow-inner' : ''}
              `}
              whileHover={interactive ? { scale: 1.1 } : {}}
              whileTap={interactive ? { scale: 0.95 } : {}}
            >
              {filled && (
                <motion.div
                  initial={{ scale: 0 }}
                  animate={{ scale: 1 }}
                  className="w-10 h-10 sm:w-12 sm:h-12 rounded-full shadow-md"
                  style={{ backgroundColor: color }}
                />
              )}
            </motion.div>
          ))}
        </div>
      </div>

      {/* Count Display */}
      <div className="text-center">
        <div className="text-6xl font-bold text-purple-600 mb-2">{count}</div>
        <p className="text-gray-600 font-semibold">
          {count === 1 ? '1 counter' : `${count} counters`}
        </p>
      </div>

      {/* Controls */}
      {interactive && (
        <div className="flex items-center space-x-4">
          <button
            onClick={removeCounter}
            disabled={count === 0}
            className="bg-red-500 hover:bg-red-600 disabled:bg-gray-300 disabled:cursor-not-allowed text-white font-bold text-2xl w-14 h-14 rounded-full shadow-lg transition-all hover:scale-110 active:scale-95"
          >
            −
          </button>

          <button
            onClick={reset}
            className="bg-gray-500 hover:bg-gray-600 text-white font-bold px-6 py-3 rounded-xl shadow-lg transition-all hover:scale-105"
          >
            Reset
          </button>

          <button
            onClick={addCounter}
            disabled={count >= maxCount}
            className="bg-green-500 hover:bg-green-600 disabled:bg-gray-300 disabled:cursor-not-allowed text-white font-bold text-2xl w-14 h-14 rounded-full shadow-lg transition-all hover:scale-110 active:scale-95"
          >
            +
          </button>
        </div>
      )}
    </div>
  );
}
