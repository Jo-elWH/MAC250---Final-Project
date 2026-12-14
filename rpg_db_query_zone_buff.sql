USE rpg_db;

SELECT c.character_name, c.race, z.zone_name, z.zone_buff
FROM Characters c
JOIN Zones z ON z.zone_id = c.current_zone_id;