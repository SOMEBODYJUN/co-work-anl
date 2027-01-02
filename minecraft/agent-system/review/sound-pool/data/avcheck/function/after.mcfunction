tellraw @a [{"text":"avcheck post "},{"score":{"name":"#ticks","objective":"avcheck"}}]
execute as @a at @s run playsound pineapple_workstation:reed.clink block @s ~ ~ ~ 0.5
scoreboard objectives remove avcheck
