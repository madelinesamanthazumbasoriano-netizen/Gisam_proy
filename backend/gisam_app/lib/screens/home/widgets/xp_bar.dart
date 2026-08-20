import 'package:flutter/material.dart';

import '../../../models/tree_model.dart';

class XpBar extends StatelessWidget {
  final TreeModel tree;

  const XpBar({
    super.key,
    required this.tree,
  });

  @override
  Widget build(BuildContext context) {
    final double progress =
        tree.experiencia / tree.xpNecesaria;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Text(
              'Nivel ${tree.nivel}',
              style: const TextStyle(
                fontWeight: FontWeight.bold,
              ),
            ),
            Text(
              '${tree.experiencia} / ${tree.xpNecesaria} XP',
            ),
          ],
        ),

        const SizedBox(height: 8),

        ClipRRect(
          borderRadius: BorderRadius.circular(20),
          child: LinearProgressIndicator(
            value: progress,
            minHeight: 14,
          ),
        ),
      ],
    );
  }
}