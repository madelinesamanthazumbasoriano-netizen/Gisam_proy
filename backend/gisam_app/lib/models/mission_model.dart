class MissionModel {
  final String id;
  final String title;
  final String description;
  final int target;
  final int rewardXp;

  int progress;
  bool completed;

  MissionModel({
    required this.id,
    required this.title,
    required this.description,
    required this.target,
    required this.rewardXp,
    this.progress = 0,
    this.completed = false,
  });

  void addProgress([int amount = 1]) {
    if (completed) {
      return;
    }

    progress += amount;

    if (progress >= target) {
      progress = target;
      completed = true;
    }
  }
}