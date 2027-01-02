scoreboard objectives add avcheck dummy
scoreboard players set #ticks avcheck 0
tellraw @a {"text":"avcheck reference"}
execute as @a at @s run playsound pineapple_workstation:reed.clink block @s ~ ~ ~ 0.5
schedule function avcheck:load 50t
