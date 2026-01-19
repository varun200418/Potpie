import React from 'react';

interface DayPlan {
    day: number;
    activities: string[];
    restaurants: string[];
}

interface ItineraryData {
    destination: string;
    duration: number;
    days: DayPlan[];
    packing_list: string[];
    tips: string[];
}

interface ItineraryProps {
    data: ItineraryData;
}

export default function Itinerary({ data }: ItineraryProps) {
    return (
        <div className="w-full max-w-4xl mx-auto space-y-8 p-6 bg-white dark:bg-zinc-900 rounded-xl shadow-lg animate-in fade-in slide-in-from-bottom-4 duration-500">
            <div className="text-center border-b pb-6 dark:border-zinc-700">
                <h2 className="text-3xl font-bold text-zinc-900 dark:text-zinc-100">
                    Trip to {data.destination}
                </h2>
                <p className="text-zinc-500 dark:text-zinc-400 mt-2">
                    {data.duration} Days Adventure
                </p>
            </div>

            <div className="space-y-6">
                <h3 className="text-xl font-semibold text-zinc-800 dark:text-zinc-200">Daily Itinerary</h3>
                <div className="grid gap-6 md:grid-cols-2">
                    {data.days.map((day) => (
                        <div
                            key={day.day}
                            className="p-5 border rounded-lg bg-zinc-50 dark:bg-zinc-800/50 dark:border-zinc-700 hover:shadow-md transition-shadow"
                        >
                            <h4 className="font-bold text-lg mb-3 text-blue-600 dark:text-blue-400">Day {day.day}</h4>

                            <div className="mb-4">
                                <h5 className="font-medium text-sm text-zinc-500 uppercase tracking-wide mb-2">Activities</h5>
                                <ul className="space-y-2">
                                    {day.activities.map((activity, idx) => (
                                        <li key={idx} className="flex items-start text-zinc-700 dark:text-zinc-300">
                                            <span className="mr-2">•</span>
                                            {activity}
                                        </li>
                                    ))}
                                </ul>
                            </div>

                            <div>
                                <h5 className="font-medium text-sm text-zinc-500 uppercase tracking-wide mb-2">Dining</h5>
                                <ul className="space-y-2">
                                    {day.restaurants.map((place, idx) => (
                                        <li key={idx} className="flex items-start text-zinc-700 dark:text-zinc-300">
                                            <span className="mr-2">🍽️</span>
                                            {place}
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        </div>
                    ))}
                </div>
            </div>

            <div className="grid md:grid-cols-2 gap-8 pt-6 border-t dark:border-zinc-700">
                <div>
                    <h3 className="text-xl font-semibold mb-4 text-zinc-800 dark:text-zinc-200">Packing List</h3>
                    <div className="bg-emerald-50 dark:bg-emerald-900/20 p-5 rounded-lg">
                        <ul className="space-y-2">
                            {data.packing_list.map((item, idx) => (
                                <li key={idx} className="flex items-center text-zinc-700 dark:text-zinc-300">
                                    <span className="mr-2 text-emerald-500">✓</span>
                                    {item}
                                </li>
                            ))}
                        </ul>
                    </div>
                </div>

                <div>
                    <h3 className="text-xl font-semibold mb-4 text-zinc-800 dark:text-zinc-200">Travel Tips</h3>
                    <div className="bg-amber-50 dark:bg-amber-900/20 p-5 rounded-lg">
                        <ul className="space-y-2">
                            {data.tips.map((tip, idx) => (
                                <li key={idx} className="flex items-start text-zinc-700 dark:text-zinc-300">
                                    <span className="mr-2 text-amber-500">💡</span>
                                    {tip}
                                </li>
                            ))}
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    );
}
