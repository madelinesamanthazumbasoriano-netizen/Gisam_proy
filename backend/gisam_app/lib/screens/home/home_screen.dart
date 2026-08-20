import 'package:flutter/material.dart';

import '../../models/tree_model.dart';
import 'widgets/tree_section.dart';
import 'widgets/user_stats.dart';
import 'widgets/gisam_drawer.dart';

class HomeScreen extends StatelessWidget {
  HomeScreen({super.key});

  final TreeModel tree = TreeModel(
    nombre: "Mi árbol",
    agua: 80,
    salud: 90,
    felicidad: 75,
    nivel: 1,
  );

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text("GISAM"),
        centerTitle: true,
      ),

      drawer: const GisamDrawer(),

      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            TreeSection(
              tree: tree,
            ),

            const SizedBox(height: 40),

            const UserStats(),
          ],
        ),
      ),
    );
  }
}