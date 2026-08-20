import 'package:flutter/material.dart';
import '../../core/services/user_service.dart';

class FriendsPage extends StatefulWidget {
  final String userId;
  final String baseUrl;
  const FriendsPage({super.key, required this.userId, required this.baseUrl});

  @override
  State<FriendsPage> createState() => _FriendsPageState();
}

class _FriendsPageState extends State<FriendsPage> {
  late final UserService api;
  String? invite;

  @override
  void initState() {
    super.initState();
    api = UserService(baseUrl: widget.baseUrl);
  }

  Future<void> generate() async {
    final token = await api.createInvite(widget.userId);
    if (mounted) setState(() => invite = token);
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('👥 Amigos')),
    body: Padding(
      padding: const EdgeInsets.all(20),
      child: Column(
        children: [
          const Text('Genera una invitación QR de corta duración.', textAlign: TextAlign.center),
          const SizedBox(height: 20),
          FilledButton.icon(
            onPressed: generate,
            icon: const Icon(Icons.qr_code_2),
            label: const Text('Generar invitación'),
          ),
          const SizedBox(height: 20),
          if (invite != null)
            SelectableText(invite!, textAlign: TextAlign.center),
          const SizedBox(height: 12),
          const Text('El token no contiene contraseñas ni secretos de la cuenta.'),
        ],
      ),
    ),
  );
}
