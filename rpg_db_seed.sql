use rpg_db;

SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE Enemies_Location;
TRUNCATE TABLE Characters;
TRUNCATE TABLE Enemies;
TRUNCATE TABLE Zones;
TRUNCATE TABLE Guilds;
TRUNCATE TABLE Accounts;
SET FOREIGN_KEY_CHECKS = 1;

INSERT INTO Accounts (username, email, last_login) VALUES
  ('shadowblade',  'shadowblade@example.com',   '2026-12-01 18:22:00'),
  ('ironmaiden',   'ironmaiden@example.com',    '2026-12-05 20:10:00'),
  ('frostbyte',    'frostbyte@example.com',     '2026-12-07 09:45:00'),
  ('gruntmaster',  'gruntmaster@example.com',   NULL),
  ('leafwhisper',  'leafwhisper@example.com', '2026-12-10 14:30:00'),
  ('stonebeard',   'stonebeard@example.com', '2026-12-11 22:05:00'),
  ('voodoojin',    'voodoojin@example.com', '2026-12-12 07:15:00'),
  ('lightbringer', 'lightbringer@example.com', NULL),
  ('axefury',      'axefury@example.com','2026-12-12 19:40:00'),
  ('moonarrow',    'moonarrow@example.com', '2026-12-13 08:00:00');

INSERT INTO Guilds (guild_name, guild_bank_gold) VALUES
  ('Iron Fist',          15000),
  ('Silver Hand',        22000),
  ('Bloodmoon Clan',      8000),
  ('Emerald Circle',     12500),
  ('Deepforge Brothers', 30000),
  ('Shadow Pact',         5000),
  ('Stormwardens',       18000),
  ('Bone Rattlers',       2500),
  ('Golden Lions',       40000),
  ('Wandering Souls',        0);

INSERT INTO Zones (zone_name, zone_buff) VALUES
  ('Elwyn Meadows',      'human_buff'),
  ('Orgrim Pass',        'orc_buff'),
  ('Zul Jungle',         'troll_buff'),
  ('Silverleaf Forest',  'elf_buff'),
  ('Ironpeak Mountains', 'dwarf_buff'),
  ('Kingsport Harbor',   'human_buff'),
  ('Ashen Badlands',     'orc_buff'),
  ('Murkwater Swamp',    'troll_buff'),
  ('Moonglade Vale',     'elf_buff'),
  ('Deepstone Caverns',  'dwarf_buff');

INSERT INTO Enemies (enemy_name, health, attack_power) VALUES
  ('Goblin Scout',     40,  6),
  ('Dire Wolf',        60,  9),
  ('Bandit Thug',      75, 11),
  ('Cave Spider',      35,  8),
  ('Swamp Lurker',     90, 13),
  ('Skeleton Warrior', 80, 12),
  ('Harpy',            55, 10),
  ('Stone Golem',     250, 20),
  ('Fire Imp',         45, 14),
  ('Ancient Dragon',  2000, 85);


INSERT INTO Characters (account_id, guild_id, current_zone_id, character_name, race, health, attack_power) VALUES
  ( 1,    6,  3, 'Vexis',      'troll', 520, 48),
  ( 2,    2,  2, 'Brienna',    'human', 610, 42),
  ( 3,    4,  10, 'Thalanor',   'elf',   430, 55),
  ( 4,    1,  2, 'Grokk',      'orc',   700, 51),
  ( 5,    4,  6, 'Sylwen',     'elf',   410, 46),
  ( 6,    5,  9, 'Durin',      'dwarf', 680, 40),
  ( 7,    8,  8, 'Zul''jin',   'troll', 560, 50),
  ( 8,    9,  2, 'Aldric',     'human', 590, 44),
  ( 9,    3,  4, 'Thrall',     'orc',   720, 53),
  (10, NULL, 1, 'Moonshadow', 'elf',   400, 38);

INSERT INTO Enemies_Location (zone_id, enemy_id) VALUES
  ( 1,  1),  
  ( 1,  3),  
  ( 2,  2),  
  ( 3,  5),  
  ( 4,  2),  
  ( 5,  8),  
  ( 7,  9),  
  ( 8,  5), 
  ( 9,  7),  
  (10,  4);  
