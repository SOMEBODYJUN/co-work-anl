execute as @a at @s run playsound minecraft:block.anvil.land block @s ~ ~ ~ 0.06
execute as @a at @s run playsound minecraft:block.stone.step block @s ~ ~ ~ 0.06
scoreboard players add #ticks avcheck 1
execute if score #ticks avcheck matches ..399 run schedule function avcheck:load 1t
execute if score #ticks avcheck matches 400 run schedule function avcheck:after 50t
