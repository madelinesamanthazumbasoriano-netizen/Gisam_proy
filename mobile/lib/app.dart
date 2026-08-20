import 'package:flutter/material.dart';
import 'core/gisam_controller.dart';
import 'core/theme.dart';
import 'features/navigation/gisam_shell.dart';

class GisamApp extends StatefulWidget {
  const GisamApp({super.key});

  @override
  State<GisamApp> createState() => _GisamAppState();
}

class _GisamAppState extends State<GisamApp> {
  final controller = GisamController();

  @override
  void initState() {
    super.initState();
    controller.init();
  }

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: controller,
      builder: (_, __) => MaterialApp(
        title: 'GISAM',
        debugShowCheckedModeBanner: false,
        theme: GisamTheme.light(),
        home: GisamShell(controller: controller),
      ),
    );
  }
}
