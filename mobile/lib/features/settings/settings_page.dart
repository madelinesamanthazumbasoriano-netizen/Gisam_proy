import 'package:flutter/material.dart';
import '../../core/services/api_service.dart';

class SettingsPage extends StatefulWidget {
  final ThemeMode themeMode;
  final ValueChanged<ThemeMode> onThemeModeChanged;

  const SettingsPage({
    super.key,
    required this.themeMode,
    required this.onThemeModeChanged,
  });

  @override
  State<SettingsPage> createState() => _SettingsPageState();
}

class _SettingsPageState extends State<SettingsPage> {
  final api = ApiService();
  Map<String, dynamic>? health;
  bool loading = false;
  late ThemeMode _themeMode;

  @override
  void initState() {
    super.initState();
    _themeMode = widget.themeMode;
  }

  void _changeTheme(bool useDarkTheme) {
    final themeMode = useDarkTheme ? ThemeMode.dark : ThemeMode.light;
    setState(() => _themeMode = themeMode);
    widget.onThemeModeChanged(themeMode);
  }

  Future<void> check() async {
    setState(() => loading = true);
    try {
      health = await api.getHealth();
    } catch (_) {
      health = {'ok': false};
    }
    if (mounted) setState(() => loading = false);
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('⚙️ Ajustes')),
    body: ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const Card(child: ListTile(
          leading: Icon(Icons.lock_outline),
          title: Text('Privacidad'),
          subtitle: Text('GISAM debe minimizar datos y evitar usar conversaciones como entrenamiento automático.'),
        )),
        const Card(child: ListTile(
          leading: Icon(Icons.notifications_none),
          title: Text('Notificaciones'),
          subtitle: Text('Configura recordatorios y misiones cuando el módulo esté conectado.'),
        )),
        Card(
          child: ListTile(
            leading: const Icon(Icons.health_and_safety_outlined),
            title: const Text('Estado del servidor'),
            subtitle: Text(
              health == null
                  ? 'Sin comprobar'
                  : health!['ok'] == true ? 'API conectada' : 'API no disponible',
            ),
            trailing: IconButton(
              onPressed: loading ? null : check,
              icon: const Icon(Icons.refresh),
            ),
          ),
        ),
        const SizedBox(height: 12),
        Card(
          child: SwitchListTile(
            secondary: Icon(
              _themeMode == ThemeMode.dark
                  ? Icons.dark_mode_outlined
                  : Icons.light_mode_outlined,
            ),
            title: const Text('Tema oscuro'),
            subtitle: Text(
              _themeMode == ThemeMode.dark
                  ? 'Vista oscura activada'
                  : 'Vista clara activada',
            ),
            value: _themeMode == ThemeMode.dark,
            onChanged: _changeTheme,
          ),
        ),
        const SizedBox(height: 12),
        const Card(
          child: ListTile(
            leading: Icon(Icons.wallpaper_outlined),
            title: Text('Fondos por sección'),
            subtitle: Text('La estructura assets/themes ya está lista para añadir fondos de Inicio, Perfil, Música, Comunidad, Tienda, Ajustes e IA.'),
          ),
        ),
      ],
    ),
  );
}
