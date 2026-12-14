create view character_overview as
select c.character_name, c.race, g.guild_name
from Characters c
left join Guilds g on g.guild_id = c.guild_id;