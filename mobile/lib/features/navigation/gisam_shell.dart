import 'package:flutter/material.dart';

import '../../core/gisam_controller.dart';
import '../../core/services/api_service.dart';
import '../chatbot/chatbot_page.dart';
import '../community/community_page.dart';
import '../friends/friends_page.dart';
import '../game/game_page.dart';
import '../home/home_page.dart';
import '../music/music_page.dart';
import '../settings/settings_page.dart';
import '../store/store_page.dart';

class GisamShell extends StatefulWidget {
  final GisamController controller;

  const GisamShell({super.key, required this.controller});

  @override
  State<GisamShell> createState() => _GisamShellState();
}

class _GisamShellState extends State<GisamShell> {
  int index = 0;

  List<Widget> get pages => [
        HomePage(controller: widget.controller),
        FriendsPage(
            userId: widget.controller.userId, baseUrl: ApiService.baseUrl),
        MusicPage(),
        CommunityPage(),
        ChatbotPage(controller: widget.controller),
      ];

  void openMore() {
    showModalBottomSheet(
      context: context,
      showDragHandle: true,
      builder: (_) => SafeArea(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            ListTile(
              leading: const Icon(Icons.music_note),
              title: const Text('Música'),
              onTap: () {
                Navigator.pop(context);
                setState(() => index = 2);
              },
            ),
            ListTile(
              leading: const Icon(Icons.games),
              title: const Text('Videojuego'),
              onTap: () {
                Navigator.pop(context);
                Navigator.push(context,
                    MaterialPageRoute(builder: (_) => const GamePage()));
              },
            ),
            ListTile(
              leading: const Icon(Icons.store),
              title: const Text('Tienda'),
              onTap: () {
                Navigator.pop(context);
                Navigator.push(context,
                    MaterialPageRoute(builder: (_) => const StorePage()));
              },
            ),
            ListTile(
              leading: const Icon(Icons.settings),
              title: const Text('Ajustes'),
              onTap: () {
                Navigator.pop(context);
                Navigator.push(context,
                    MaterialPageRoute(builder: (_) => const SettingsPage()));
              },
            ),
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    if (widget.controller.loading) {
      return const Scaffold(body: Center(child: CircularProgressIndicator()));
    }

    return Scaffold(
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
