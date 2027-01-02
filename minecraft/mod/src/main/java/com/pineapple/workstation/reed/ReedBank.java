package com.pineapple.workstation.reed;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Random;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.LanternBlock;
import net.minecraft.world.level.block.RotatedPillarBlock;
import net.minecraft.world.level.block.StairBlock;
import net.minecraft.world.level.block.StandingSignBlock;
import net.minecraft.world.level.block.entity.SignBlockEntity;
import net.minecraft.world.level.block.entity.SignText;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.Half;
import net.minecraft.world.phys.AABB;

import static net.minecraft.core.Direction.*;
import static net.minecraft.world.level.block.Blocks.*;

/**
 * A flat-world expedition map. All coordinates are local. The same plan defines
 * the footprint, the preflight, the physical build and the interaction sockets.
 * Positive Z leads from the telephone service to the nested timber coffins.
 */
final class ReedBank {
    private static final Block EDGE = ReedSite.STRIP.get(), EYE = ReedSite.EYE.get();
    private static final Block BLACK = DARK_OAK_PLANKS, RED = STRIPPED_MANGROVE_LOG;
    private static final Block BEAM = STRIPPED_DARK_OAK_LOG, PALE = STRIPPED_BIRCH_LOG;
    private final Map<BlockPos, BlockState> plan = new HashMap<>();
    private final List<Board> boards = new ArrayList<>();
    private record Board(BlockPos pos, String[] lines) {}
    private final Random random = new Random(0x4C55434841L);

    static int place(ServerPlayer owner) {
        var level = owner.serverLevel();
        var origin = owner.blockPosition().south(5);
        var bank = new ReedBank();
        bank.land();
        bank.exchange();
        bank.stairway();
        bank.chambers();
        bank.offerings();
        return bank.install(level, owner, origin);
    }
    private int install(ServerLevel level, ServerPlayer owner, BlockPos origin) {
        if (origin.getY() + 18 > level.getMaxBuildHeight()) return fail(owner, "堤顶超高。");
        var min = origin.offset(-21, 0, 0);
        var max = origin.offset(21, 18, 52);
        if (!level.getWorldBorder().isWithinBounds(min) || !level.getWorldBorder().isWithinBounds(max))
            return fail(owner, "越出世界边缘。");
        for (var entity : level.getEntities((net.minecraft.world.entity.Entity) null, new AABB(min.getX(), min.getY(), min.getZ(), max.getX(), max.getY(), max.getZ()))) {
            if (entity.isAlive() && !entity.isSpectator()) return fail(owner,
                    "有人或动物占地 " + entity.blockPosition().toShortString());
        }
        for (var rel : plan.keySet()) {
            var p = origin.offset(rel);
            var bs = level.getBlockState(p);
            if (!bs.isAir() && !bs.is(SHORT_GRASS) && !bs.is(FERN)) return fail(owner,
                    "遇到已有方块 " + p.toShortString());
            if (rel.getY() == 0 && !level.getBlockState(p.below()).isFaceSturdy(level, p.below(), UP))
                return fail(owner, "堤底悬空 " + p.toShortString());
        }
        // Two passes: put load-bearing pieces in before things that depend on neighbours.
        for (int pass = 0; pass <= 1; pass++) {
            for (var entry : plan.entrySet()) {
                var bs = entry.getValue();
                if (bs.isAir()) continue;
                boolean late = bs.is(LANTERN) || bs.is(SOUL_LANTERN) || bs.is(DARK_OAK_SIGN)
                        || bs.is(SHORT_GRASS) || bs.is(DEAD_BUSH) || bs.is(RED_CARPET)
                        || bs.is(FERN) || bs.is(OAK_LEAVES) || bs.is(CANDLE);
                if (late == (pass == 1))
                    level.setBlock(origin.offset(entry.getKey()), bs, Block.UPDATE_CLIENTS);
            }
        }
        for (var board : boards) {
            var p = origin.offset(board.pos);
            if (level.getBlockEntity(p) instanceof SignBlockEntity sign) {
                var text = new SignText().setColor(DyeColor.WHITE).setHasGlowingText(true);
                for (int i = 0; i < board.lines.length; i++) text = text.setMessage(i, Component.literal(board.lines[i]));
                sign.setText(text, true);
                sign.setText(text, false);
                sign.setWaxed(true);
                sign.setChanged();
                var bs = level.getBlockState(p);
                level.sendBlockUpdated(p, bs, bs, 3);
            }
        }
        ReedSite.add(level, origin);
        ReedBeast.spawn(level, origin);
        owner.sendSystemMessage(Component.literal("芦汊 · 借一只耳朵   |   南面堤脚，有盏灯还亮着。"));
        return 1;
    }
    private int fail(ServerPlayer p, String message) {
        p.sendSystemMessage(Component.literal("未安放芦汊 · " + message + " 站在平坦空地北侧再试。"));
        return 0;
    }
    private void put(int x,int y,int z, BlockState bs) { plan.put(new BlockPos(x,y,z),bs); }
    private void put(int x,int y,int z, Block b) { put(x,y,z,b.defaultBlockState()); }
    private void box(int a,int b,int c,int d,int e,int f, Block block) {
        for (int x=a;x<=d;x++) for (int y=b;y<=e;y++) for (int z=c;z<=f;z++) put(x,y,z,block);
    }
    private void lintel(int x, int y, int z, int end, Block pillar) {
        for (int i=x;i<=end;i++) put(i,y,z,pillar.defaultBlockState().setValue(RotatedPillarBlock.AXIS,Axis.X));
    }
    private void plank(int x,int y,int z,int end,Block pillar) {
        for (int i=z;i<=end;i++) put(x,y,i,pillar.defaultBlockState().setValue(RotatedPillarBlock.AXIS,Axis.Z));
    }
    private void stair(int x, int y, int z, Block b, Direction d, boolean invert) {
        put(x,y,z,b.defaultBlockState().setValue(StairBlock.FACING,d).setValue(StairBlock.HALF,invert?Half.TOP:Half.BOTTOM));
    }
    private void lamp(int x,int y,int z,boolean cool) {
        put(x,y,z,(cool ? SOUL_LANTERN : LANTERN).defaultBlockState().setValue(LanternBlock.HANGING,true));
    }
    private void sign(int x,int y,int z,String... lines) {
        put(x,y,z,DARK_OAK_SIGN.defaultBlockState().setValue(StandingSignBlock.ROTATION,8));
        boards.add(new Board(new BlockPos(x,y,z),lines));
    }
    private Block choose(Block... blocks) { return blocks[random.nextInt(blocks.length)]; }

    private void land() {
        // Compact clay core, grassy battered slopes and low, irregular reed scrub.
        for (int x=-20;x<=20;x++) for (int z=2;z<=51;z++) {
            int side=20-Math.abs(x);
            int ramp=z-5;
            int height=Math.min(11,Math.min(side+side/2,Math.min(ramp,52-z)));
            if (height>3 && (x*x + 3*z)%11 < 2) height--;
            if (height<1) continue;
            for (int y=0;y<height-1;y++) put(x,y,z, y<height-3 ? PACKED_MUD :
                    choose(DIRT,DIRT,ROOTED_DIRT,COARSE_DIRT));
            put(x,height-1,z,choose(GRASS_BLOCK,GRASS_BLOCK,GRASS_BLOCK,COARSE_DIRT,ROOTED_DIRT));
            if (random.nextInt(5)==0) {
                put(x,height-1,z,GRASS_BLOCK);
                put(x,height,z,choose(SHORT_GRASS,FERN,SHORT_GRASS));
            }
            if (Math.abs(x)>9 && random.nextInt(27)==0)
                put(x,height,z,OAK_LEAVES.defaultBlockState().setValue(net.minecraft.world.level.block.LeavesBlock.PERSISTENT,true));
        }
        for (int side : new int[]{-1,1}) {
            for (int n=0;n<3;n++) {
                int x=side*(8+n*3), z=7+n;
                for(int i=-1;i<=1;i++) for(int j=0;j<=1;j++) {
                    int h=2+n+j;
                    put(x+i,h-1,z+j,ROOTED_DIRT);
                    int size=random.nextInt(3)+1;
                    box(x+i,h,z+j,x+i,h+size-1,z+j,choose(STRIPPED_BAMBOO_BLOCK,MOSS_BLOCK,OAK_LOG));
                    put(x+i,h+size,z+j,OAK_LEAVES.defaultBlockState()
                            .setValue(net.minecraft.world.level.block.LeavesBlock.PERSISTENT,true));
                }
            }
        }
    }

    private void exchange() {
        // Brick substation, enamel phone, patched oxidised roof. A different period from the lacquer.
        box(-6,0,2,-1,0,6,BRICKS);
        box(-6,1,5,-1,3,5,MUD_BRICKS);
        box(-6,2,5,-1,2,5,LIGHT_BLUE_STAINED_GLASS);
        for (int x : new int[]{-6,-1}) for (int z : new int[]{2,5}) box(x,1,z,x,4,z,STRIPPED_SPRUCE_LOG);
        for (int x=-7;x<=0;x++) {
            for(int z=1;z<=6;z++) put(x,4,z,choose(WAXED_WEATHERED_CUT_COPPER,WAXED_OXIDIZED_CUT_COPPER));
            stair(x,4,0,WAXED_WEATHERED_CUT_COPPER_STAIRS,SOUTH,false);
        }
        for (int x : new int[]{-5,-2}) lamp(x,3,2,false);
        box(-4,1,4,-2,1,4,SPRUCE_PLANKS);
        sign(-4,2,4,"芦汊防汛","九六年秋","← 公用电话","右键接听");
        plan.put(ReedSite.PHONE, ReedSite.desk(4));
        put(-5,1,4,BARREL);
        put(-5,2,4,POTTED_FERN);
        for(int x=-5;x<=-1;x++) stair(x,0,1,BRICK_STAIRS,SOUTH,false);
        box(3,0,3,3,0,3,MUD_BRICKS);
        sign(3,1,3,"堤下有楚椁","狗熟路，别拴","收杯找公话","八颗绿宝石  →");
        // Old utility pole. Insulators and a broken line end make the embankment visible from afar.
        box(6,0,5,6,8,5,STRIPPED_SPRUCE_LOG);
        lintel(4,7,5,8,BEAM);
        for(int i=4;i<=8;i+=2) put(i,8,5,SMOOTH_QUARTZ_SLAB);
        put(6,3,5,RED_CONCRETE);
        put(6,4,5,WHITE_CONCRETE);
        // Ragged end of the old phone line is still anchored at both ends.
        for(int x=0;x<=4;x++) put(x,6,5,CHAIN.defaultBlockState()
                .setValue(net.minecraft.world.level.block.ChainBlock.AXIS,Axis.X));
        put(0,5,5,CHAIN);
        put(0,6,5,STRIPPED_SPRUCE_LOG);
        put(4,6,5,CHAIN);
        lamp(4,5,5,false);
    }

    private void stairway() {
        for (int z=6;z<=21;z++) {
            int h=Math.min(6,Math.min(z-5,21-z));
            int feet=Math.max(1,h);
            for (int x=-3;x<=3;x++) {
                box(x,feet,z,x,Math.max(feet+3,12),z,AIR);
                box(x,0,z,x,feet-1,z,MUD_BRICKS);
                if (Math.abs(x)<=2) {
                    if (z>=6 && z<=11) stair(x,feet-1,z,STONE_BRICK_STAIRS,SOUTH,false);
                    else if(z>=16 && z<=20) stair(x,feet,z,SPRUCE_STAIRS,NORTH,false);
                    else put(x,feet-1,z,choose(STRIPPED_SPRUCE_LOG,SPRUCE_PLANKS,MUD_BRICKS));
                } else {
                    int top=z<=15 ? feet : 10;
                    box(x,feet,z,x,top,z,choose(MUD_BRICKS,PACKED_MUD,BRICKS));
                    if (z==8 || z==12 || z==15) put(x,feet+1,z,LANTERN);
                }
            }
            if (z>=16) {
                lintel(-3,9,z,3,BEAM);
                box(-3,10,z,3,10,z,GRASS_BLOCK);
                if (z==16 || z==19) {
                    lintel(-3,8,z,3,STRIPPED_SPRUCE_LOG);
                    for (int side : new int[]{-2,2}) lamp(side,7,z,false);
                }
            }
        }
        // The flood crew set a patchwork of posts across the breach.
        for (int x : new int[]{-3,3}) {
            box(x,6,14,x,10,14,BEAM);
            put(x,7,14,RED);
            put(x,9,14,STRIPPED_OAK_LOG);
            put(x,11,14,EDGE);
        }
        lintel(-4,10,14,4,RED);
        for (int x=-5;x<=5;x++) {
            put(x,11,14,Math.abs(x)>3?DARK_OAK_SLAB:BLACK);
            if (Math.abs(x)<4) put(x,12,14,DARK_OAK_SLAB);
        }
        for (int side : new int[]{-2,2}) lamp(side,9,14,false);
        put(0,10,14,EYE);
    }

    private void chambers() {
        // The exterior core is already solid. These three volumes cut out a ribbed timber chamber.
        box(-13,0,21,13,7,42,BLACK);
        box(-12,1,22,12,6,41,AIR);
        box(-2,1,21,2,6,21,AIR);
        for(int x=-12;x<=12;x++) {
            plank(x,0,22,41,Math.abs(x)==6 ? RED : choose(BEAM,STRIPPED_SPRUCE_LOG,BEAM));
            plank(x,7,22,41,Math.abs(x)==3 || Math.abs(x)==10 ? RED : BEAM);
        }
        for (int z : new int[]{22,26,30,34,38,41}) {
            lintel(-12,6,z,12,RED);
            for(int x : new int[]{-11,-6,6,11}) {
                // The two rear corners leave room to approach from the coffin.
                // The east transfer beam below takes load on either side of the viewing bay.
                if ((Math.abs(x) == 6 && z == 38) || (x == 6 && z == 30)) continue;
                box(x,1,z,x,5,z,BEAM);
                put(x,1,z,EDGE);
                put(x,5,z,EDGE);
            }
        }
        // Inner chamber sits higher than the lean-tos. The crown has a pierced gold diamond.
        for (int x=-5;x<=5;x++) for(int z=23;z<=40;z++) {
            int h=9-Math.abs(x)/2;
            box(x,6,z,x,h-1,z,AIR);
            put(x,h,z,Math.abs(x)==4 ? EDGE : BLACK);
            if (z==27 || z==31 || z==35 || z==39 || z==23) put(x,h-1,z,RED);
            if ((z==30 || z==32) && Math.abs(x)==1 || (z==31 && Math.abs(x)==2))
                put(x,h-1,z,OCHRE_FROGLIGHT);
        }
        for(int s : new int[]{-1,1}) {
            for(int z=22;z<=41;z++) {
                int x=s*13;
                put(x,2,z,EDGE);
                put(x,5,z,RED);
                if (z%4==1) {
                    put(x,3,z,EYE);
                    put(x,4,z,RED);
                }
                if (z%3==0) put(s*2,0,z,EDGE);
                if (z%2==0) put(s*5,0,z,RED);
            }
            // A pair of timber posts carries the eastern header. Keep the west centre post as cover.
            int[] posts = s < 0 ? new int[]{23,27,31,35,39} : new int[]{23,27,29,33,35,39};
            for(int z : posts) {
                int x=s*4;
                box(x,1,z,x,6,z,RED);
                put(x,1,z,BLACK);
                put(x,2,z,z==31 ? BEAM : EDGE);
                put(x,5,z,EDGE);
                put(x,6,z,BEAM);
                stair(x-s,5,z,DARK_OAK_STAIRS,s>0 ? EAST : WEST,true);
                stair(x+s,5,z,DARK_OAK_STAIRS,s>0 ? WEST : EAST,true);
                put(x-s,6,z,EDGE);
                lamp(x-s,4,z,z==31 || s<0 && z==35 || s>0 && (z==29 || z==33));
                box(x,5,z-1,x,5,z+1,BEAM);
                put(x,5,z,EDGE);
            }
            for (int z : new int[]{24,27,31,35,39}) put(s*3,0,z,EYE);
            for (int z : new int[]{24,28,32,36,40}) {
                put(s*12,1,z,BLACK);
                put(s*12,2,z,LANTERN);
            }
            // Screens divide the outer passage from the chamber. Their openings align with the safe posts.
            for (int z=27;z<=35;z++) {
                int x=s*6;
                if (z>=30 && z<=32 || s>0 && (z==29 || z==33)) continue;
                box(x,1,z,x,4,z,BLACK);
                put(x,2,z,EDGE);
                if (z==28 || z==34) put(x,3,z,EYE);
                if (z==29 || z==33) put(x,3,z,DARK_OAK_FENCE);
            }
        }
        // Tie the two posts above eye height, and bridge the short setback at the rear.
        plank(4,5,30,32,BEAM);
        put(4,5,31,EDGE);
        plank(6,5,26,39,BEAM);
        box(6,1,39,6,4,39,BEAM);
        for (int z : new int[]{28,34,39}) {
            put(6,1,z,EDGE);
            put(6,5,z,EDGE);
        }
        for (int z=29;z<=33;z++) {
            put(6,1,z,BEAM);
            put(6,2,z,EDGE);
            put(6,3,z,SPRUCE_FENCE);
        }
        // Width matters: the player's bounding box can touch the high half of a stair
        // even from an apparent side opening. The preceding slab makes both halves walkable.
        for (int z : new int[]{25,37}) {
            put(5,0,z,EYE);
            put(6,1,z,SPRUCE_SLAB);
        }
        // East catwalk with visible rises, worn treads and a place to see the guardian from above.
        for(int x=7;x<=10;x++) {
            stair(x,1,25,SPRUCE_STAIRS,SOUTH,false);
            stair(x,1,37,SPRUCE_STAIRS,NORTH,false);
            for(int z=26;z<=36;z++) {
                put(x,1,z,BEAM);
                if(z==26 || z==36) stair(x,2,z,SPRUCE_STAIRS,z==26?SOUTH:NORTH,false);
                else put(x,2,z,x==7 || x==10 ? STRIPPED_SPRUCE_LOG : SPRUCE_PLANKS);
            }
        }
        for(int z : new int[]{28,31,34}) {
            put(10,3,z,DARK_OAK_FENCE);
            put(10,4,z,LANTERN);
        }
        for (int z : new int[]{24,36}) {
            for (int x=-11;x<=-7;x++) {
                if(x==-10 || x==-9) continue;
                put(x,1,z,DARK_OAK_SLAB);
            }
        }
        sign(3,1,23,"等狗到身边","抬角躲柱后","←  上检修廊","右手是西厢  →");
        sign(-8,1,24,"西厢 · 配对案","小樊留字","一声犬吠","能哄它片刻");
        // The waiting step is outside the sound cone. Its smaller width leaves the entrance clear.
        put(-3,1,24,SOUL_LANTERN);
    }

    private void offerings() {
        // Long coffin and outer case. Staggered ends, feet and red-on-black silk change the silhouette.
        box(-4,1,40,4,1,41,BEAM);
        box(-4,2,40,4,2,41,EDGE);
        box(-3,3,40,3,3,41,RED);
        box(-3,4,40,3,4,41,DARK_OAK_SLAB);
        for(int x : new int[]{-3,0,3}) {
            put(x,2,40,BLACK);
            put(x,3,40,EDGE);
            put(x,4,40,BLACK);
        }
        put(0,3,40,BLACK);
        for(int x : new int[]{-5,5}) {
            put(x,1,40,RED);
            put(x,2,40,EDGE);
            put(x,3,40,LANTERN);
        }
        for(int z : new int[]{37,38,39}) for(int x=-2;x<=2;x++)
            put(x,0,z,Math.abs(x)==2 ? EDGE : RED);
        for(int side : new int[]{-1,1}) {
            box(side*2,1,38,side*2,1,38,POLISHED_BLACKSTONE_SLAB);
            put(side,1,39,RED_CARPET);
            for (int z=31;z<=35;z++) {
                put(-10+side*2,0,z,EDGE);
                if(z==33 || z==35) put(-10+side*2,1,z,RED_CARPET);
            }
        }
        // From the coffin the visitor sees two raised cyan lamps and the empty recess between them.
        for (int x : new int[]{-11,-9}) {
            put(x,1,35,EDGE);
            put(x,2,35,SOUL_LANTERN);
        }
        for (int x=-11;x<=-9;x++) put(x,0,35,EDGE);
        for (int x=-9;x<=-3;x++) put(x,0,37,x%2==0 ? DARK_PRISMARINE : WARPED_PLANKS);
        for (int z=26;z<=36;z++) put(-9,0,z,DARK_PRISMARINE);
        sign(-7,1,38,"沿青灯走","西厢双杯案","守线员小樊","←  近路");
        put(-7,1,37,SOUL_LANTERN);
        for (int x : new int[]{-2,2}) put(x,0,36,RED);
        sign(-2,1,39,"漆耳杯","空手取杯","持杯再放回","当心来时路");
        plan.put(ReedSite.TABLE, ReedSite.desk(1));
        plan.put(ReedSite.PAIR, ReedSite.desk(2));
        // A quiet floor pattern rather than a fenced-off arena.
        for (int x=-2;x<=2;x++) for(int z=29;z<=33;z++) {
            int ring=Math.abs(x)+Math.abs(z-31);
            put(x,0,z,ring==2 ? DARK_PRISMARINE : ring<=1 ? OCHRE_FROGLIGHT : BLACK);
        }
    }
}
