import 'package:flutter/material.dart';

import '../../core/gisam_controller.dart';
import '../chatbot/chatbot_page.dart';
import '../community/community_page.dart';
import '../friends/friends_page.dart';
import '../game/game_page.dart';
import '../home/home_page.dart';
import '../music/music_page.dart';
import '../profile/profile_page.dart';
import '../settings/settings_page.dart';
import '../store/store_page.dart';

class GisamShell extends StatefulWidget {
  final GisamController controller;
  final ThemeMode themeMode;
  final ValueChanged<ThemeMode> onThemeModeChanged;

  const GisamShell({
    super.key,
    required this.controller,
    required this.themeMode,
    required this.onThemeModeChanged,
  });

  @override
  State<GisamShell> createState() => _GisamShellState();
}

class _GisamShellState extends State<GisamShell> {
  int index = 0;

  List<Widget> get pages => [
        HomePage(controller: widget.controller),
        FriendsPage(controller: widget.controller),
        MusicPage(controller: widget.controller),
        CommunityPage(),
        ChatbotPage(controller: widget.controller),
      ];

  void _openPage(Widget page) {
    Navigator.pop(context);
    Navigator.push(context, MaterialPageRoute(builder: (_) => page));
  }

  @override
  Widget build(BuildContext context) {
    if (widget.controller.loading) {
      return const Scaffold(body: Center(child: CircularProgressIndicator()));
    }

    return Scaffold(
      appBar: AppBar(
        title: const Text('GISAM'),
      ),
      drawer: NavigationDrawer(
        selectedIndex: null,
        onDestinationSelected: (value) {
          switch (value) {
            case 0:
              Navigator.pop(context);
              setState(() => index = 0);
              return;
            case 1:
              _openPage(ProfilePage(controller: widget.controller));
              return;
            case 2:
              _openPage(const StorePage());
              return;
            case 3:
              _openPage(SettingsPage(
                themeMode: widget.themeMode,
                onThemeModeChanged: widget.onThemeModeChanged,
              ));
              return;
            case 4:
              _openPage(const GamePage());
              return;
          }
        },
        children: const [
          Padding(
            padding: EdgeInsets.fromLTRB(28, 20, 16, 10),
            child: Text('Explorar', style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold)),
          ),
          NavigationDrawerDestination(icon: Icon(Icons.home_outlined), selectedIcon: Icon(Icons.home), label: Text('Inicio')),
          NavigationDrawerDestination(icon: Icon(Icons.person_outline), selectedIcon: Icon(Icons.person), label: Text('Perfil')),
          NavigationDrawerDestination(icon: Icon(Icons.store_outlined), selectedIcon: Icon(Icons.store), label: Text('Tienda')),
          NavigationDrawerDestination(icon: Icon(Icons.settings_outlined), selectedIcon: Icon(Icons.settings), label: Text('Ajustes')),
          NavigationDrawerDestination(icon: Icon(Icons.sports_esports_outlined), selectedIcon: Icon(Icons.sports_esports), label: Text('Videojuego')),
        ],
      ),
      body: IndexedStack(index: index, children: pages),
      floatingActionButton: FloatingActionButton(
        onPressed: () => setState(() => index = 4),
        child: const Icon(Icons.smart_toy),
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: index,
        onDestinationSelected: (value) => setState(() => index = value),
        destinations: const [
          NavigationDestination(
              icon: Icon(Icons.home_outlined),
              selectedIcon: Icon(Icons.home),
              label: 'Inicio'),
          NavigationDestination(
              icon: Icon(Icons.people_outline),
              selectedIcon: Icon(Icons.people),
              label: 'Amigos'),
          NavigationDestination(
              icon: Icon(Icons.music_note_outlined),
              selectedIcon: Icon(Icons.music_note),
              label: 'Música'),
          NavigationDestination(
              icon: Icon(Icons.groups_outlined),
              selectedIcon: Icon(Icons.groups),
              label: 'Comunidad'),
          NavigationDestination(
              icon: Icon(Icons.smart_toy_outlined),
              selectedIcon: Icon(Icons.smart_toy),
              label: 'IA'),
        ],
      ),
    );
  }
}
