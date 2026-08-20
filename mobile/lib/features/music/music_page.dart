import 'package:flutter/material.dart';

class MusicPage extends StatelessWidget {
  const MusicPage({super.key});

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('🎵 Música')),
    body: ListView(
      padding: const EdgeInsets.all(20),
      children: const [
        Card(child: ListTile(
          leading: Icon(Icons.music_note),
          title: Text('Música de GISAM'),
          subtitle: Text('Preparado para integración con un proveedor de música.'),
        )),
        Card(child: ListTile(
          leading: Icon(Icons.link),
          title: Text('Spotify'),
          subtitle: Text('Se conectará mediante OAuth cuando tengas las credenciales.'),
        )),
      ],
    ),
  );
}
