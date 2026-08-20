import 'package:flutter/material.dart';

class GisamDrawer extends StatelessWidget {
  const GisamDrawer({super.key});

  @override
  Widget build(BuildContext context) {
    return Drawer(
      child: ListView(
        padding: EdgeInsets.zero,
        children: [
          const DrawerHeader(
            child: Center(
              child: Text(
                "GISAM",
                style: TextStyle(
                  fontSize: 28,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ),
          ),

          _menuItem(
            context,
            Icons.home,
            "Inicio",
          ),

          _menuItem(
            context,
            Icons.person,
            "Amigo",
          ),

          _menuItem(
            context,
            Icons.music_note,
            "Música",
          ),

          _menuItem(
            context,
            Icons.people,
            "Comunidad",
          ),

          _menuItem(
            context,
            Icons.chat,
            "Chatbot",
          ),

          _menuItem(
            context,
            Icons.sports_esports,
            "Videojuego",
          ),

          _menuItem(
            context,
            Icons.store,
            "Tienda",
          ),

          _menuItem(
            context,
            Icons.settings,
            "Ajustes",
          ),
        ],
      ),
    );
  }

  Widget _menuItem(
      BuildContext context,
      IconData icon,
      String title,
      ) {
    return ListTile(
      leading: Icon(icon),
      title: Text(title),
      onTap: () {
        Navigator.pop(context);
      },
    );
  }
}