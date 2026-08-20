import 'package:flutter/material.dart';

class UserStats extends StatelessWidget {
  const UserStats({super.key});

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        const Text(
          "Mis estadísticas",
          style: TextStyle(
            fontSize: 22,
            fontWeight: FontWeight.bold,
          ),
        ),

        const SizedBox(height: 15),

        const Text("⭐ Progreso"),
        const Text("❤️ Bienestar"),
        const Text("🔥 Racha"),
      ],
    );
  }
}