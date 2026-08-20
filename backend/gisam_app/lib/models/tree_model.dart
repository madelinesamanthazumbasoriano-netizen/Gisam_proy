class TreeModel {
  String nombre;

  int agua;
  int salud;
  int felicidad;

  int nivel;
  int experiencia;

  TreeModel({
    required this.nombre,
    required this.agua,
    required this.salud,
    required this.felicidad,
    required this.nivel,
    this.experiencia = 0,
  });

  int get xpNecesaria {
    return 100 + ((nivel - 1) * 50);
  }

  void agregarXP(int cantidad) {
    experiencia += cantidad;

    while (experiencia >= xpNecesaria) {
      experiencia -= xpNecesaria;
      nivel++;
    }
  }

  void regar() {
    if (agua < 100) {
      agua += 10;

      if (agua > 100) {
        agua = 100;
      }
    }
  }

  void cuidar() {
    if (salud < 100) {
      salud += 10;

      if (salud > 100) {
        salud = 100;
      }
    }
  }

  void jugar() {
    if (felicidad < 100) {
      felicidad += 10;

      if (felicidad > 100) {
        felicidad = 100;
      }
    }
  }
}