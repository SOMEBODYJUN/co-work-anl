data modify entity @e[tag=probe_pet,limit=1] Owner set from entity @s UUID
tag @s add pineapple_probe_owner
data modify storage pineapple_probe:state needs_owner set value 0b
