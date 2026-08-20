import 'package:flutter/material.dart';
import '../../core/services/user_service.dart';

class ProfilePage extends StatefulWidget {
  final String userId;
  final String baseUrl;
  const ProfilePage({super.key, required this.userId, required this.baseUrl});

  @override
  State<ProfilePage> createState() => _ProfilePageState();
}

class _ProfilePageState extends State<ProfilePage> {
  late final UserService api;
  Map<String, dynamic>? data;

  @override
  void initState() {
    super.initState();
    api = UserService(baseUrl: widget.baseUrl);
    load();
  }

  Future<void> load() async {
    final result = await api.profile(widget.userId);
    if (mounted) setState(() => data = result);
  }

  @override
  Widget build(BuildContext context) {
    final p = data?['profile'] as Map<String, dynamic>?;
    final t = data?['tree'] as Map<String, dynamic>?;
    return Scaffold(
      appBar: AppBar(title: const Text('👤 Perfil')),
      body: data == null
          ? const Center(child: CircularProgressIndicator())
          : ListView(
              padding: const EdgeInsets.all(20),
              children: [
                CircleAvatar(radius: 42, child: Text((p?['display_name'] ?? 'G').toString()[0])),
                const SizedBox(height: 12),
                Center(child: Text('${p?['display_name']}', style: const TextStyle(fontSize: 24, fontWeight: FontWeight.bold))),
                const SizedBox(height: 20),
                Card(child: ListTile(title: const Text('Nivel'), trailing: Text('${t?['level']}'))),
                Card(child: ListTile(title: const Text('XP'), trailing: Text('${t?['xp']} / ${t?['xp_required']}'))),
                Card(child: ListTile(title: const Text('💧 Agua'), trailing: Text('${t?['water']}'))),
                Card(child: ListTile(title: const Text('❤️ Salud del árbol'), trailing: Text('${t?['health']}'))),
                Card(child: ListTile(title: const Text('😊 Felicidad'), trailing: Text('${t?['happiness']}'))),
              ],
            ),
    );
  }
}
