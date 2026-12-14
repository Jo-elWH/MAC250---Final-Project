CREATE DATABASE IF NOT EXISTS rpg_db;

USE rpg_db;

-- This drops the tables in reverse dependecies order in order for the script to be rerun

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS Enemies_Location;
DROP TABLE IF EXISTS Guilds;
DROP TABLE IF EXISTS Characters;
DROP TABLE IF EXISTS Enemies;
DROP TABLE IF EXISTS Zones;
DROP TABLE IF EXISTS Accounts;
SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE Accounts (
  account_id     INT PRIMARY KEY AUTO_INCREMENT,
  username       VARCHAR(50)  NOT NULL UNIQUE,
  email          VARCHAR(255) NOT NULL UNIQUE,
  created_at     TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  last_login     TIMESTAMP    NULL
);

CREATE TABLE Guilds (
  guild_id         INT PRIMARY KEY AUTO_INCREMENT,
  guild_name       VARCHAR(100) NOT NULL UNIQUE,
  guild_bank_gold  BIGINT    NOT NULL DEFAULT 0,
  created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Zones (
  zone_id    INT PRIMARY KEY AUTO_INCREMENT,
  zone_name  VARCHAR(100) NOT NULL UNIQUE,
  zone_buff  ENUM('human_buff','orc_buff','troll_buff','elf_buff','dwarf_buff') NOT NULL
);

CREATE TABLE Enemies (
  enemy_id      INT PRIMARY KEY AUTO_INCREMENT,
  enemy_name    VARCHAR(50) NOT NULL UNIQUE,
  health        INT NOT NULL,
  attack_power  INT NOT NULL
);


CREATE TABLE Characters (
  character_id     INT PRIMARY KEY AUTO_INCREMENT,
  account_id       INT NOT NULL,
  guild_id         INT NULL,
  current_zone_id  INT NOT NULL,
  character_name   VARCHAR(50) NOT NULL UNIQUE,
  race             ENUM('human','orc','troll','elf','dwarf') NOT NULL DEFAULT 'human',
  health           INT NOT NULL,
  attack_power     INT NOT NULL,
  FOREIGN KEY (account_id)      REFERENCES Accounts(account_id),
  FOREIGN KEY (guild_id)        REFERENCES Guilds(guild_id) ON DELETE SET NULL,
  FOREIGN KEY (current_zone_id) REFERENCES Zones(zone_id)
);

CREATE TABLE Enemies_Location (
  zone_id   INT NOT NULL,
  enemy_id  INT NOT NULL,
  PRIMARY KEY (zone_id, enemy_id),
  FOREIGN KEY (zone_id)  REFERENCES Zones(zone_id)    ON DELETE CASCADE,
  FOREIGN KEY (enemy_id) REFERENCES Enemies(enemy_id) ON DELETE CASCADE
);
