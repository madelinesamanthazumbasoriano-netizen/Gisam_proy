import 'package:flutter/material.dart';

import '../../../models/mission_model.dart';

class MissionCard extends StatelessWidget {
  final MissionModel mission;

  const MissionCard({
    super.key,
    required this.mission,
  });

  @override
  Widget build(BuildContext context) {
    final double progress =
        mission.progress / mission.target;

    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                const Text(
                  '🎯',
                  style: TextStyle(fontSize: 24),
                ),

                const SizedBox(width: 10),

                Expanded(
                  child: Text(
                    mission.title,
                    style: const TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),

                if (mission.completed)
                  const Icon(
                    Icons.check_circle,
                  ),
              ],
            ),

            const SizedBox(height: 8),

            Text(mission.description),

            const SizedBox(height: 12),

            LinearProgressIndicator(
              value: progress,
            ),

            const SizedBox(height: 8),

            Row(
              mainAxisAlignment:
              MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  '${mission.progress}/${mission.target}',
                ),

                Text(
                  '+${mission.rewardXp} XP ⭐',
                  style: const TextStyle(
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}