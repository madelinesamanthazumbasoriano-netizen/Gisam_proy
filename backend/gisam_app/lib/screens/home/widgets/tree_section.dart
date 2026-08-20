import 'package:flutter/material.dart';
import '../../../models/tree_model.dart';

class TreeSection extends StatelessWidget {
  final TreeModel tree;

  const TreeSection({
    super.key,
    required this.tree,
  });

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        const Text(
          "🌳",
          style: TextStyle(
            fontSize: 100,
          ),
        ),

        const SizedBox(height: 10),

        Text(
          tree.nombre,
          style: const TextStyle(
            fontSize: 28,
            fontWeight: FontWeight.bold,
          ),
        ),

        const SizedBox(height: 15),

        Text("💧 Agua: ${tree.agua}%"),
        Text("❤️ Salud: ${tree.salud}%"),
        Text("😊 Felicidad: ${tree.felicidad}%"),
        Text("🌱 Nivel: ${tree.nivel}"),
      ],
    );
  }
}