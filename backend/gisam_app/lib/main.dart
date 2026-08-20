import 'package:flutter/material.dart';

import 'screens/home/home_screen.dart';

void main() {
  runApp(const GisamApp());
}

class GisamApp extends StatelessWidget {
  const GisamApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: "GISAM",
      debugShowCheckedModeBanner: false,
      home: const HomeScreen(),
    );
  }
}