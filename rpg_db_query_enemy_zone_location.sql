USE rpg_db;

SELECT e.enemy_name, z.zone_name
FROM Enemies e
JOIN Enemies_Location el ON el.enemy_id = e.enemy_id
JOIN Zones z ON z.zone_id = el.zone_id;