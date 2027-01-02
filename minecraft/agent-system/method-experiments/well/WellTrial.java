import java.io.IOException;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.NbtIo;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/** F4 x L3. A proposed server-side decision, not a registered mod or a client test. */
public final class WellTrial {
    enum Finding { OPEN, LETTER, PLAN }
    enum Cue { NONE, DRY_BRICK, RETURNING_DOG }
    enum Effect { BLOCKED, PREVIEW, LOST_SIGNATURE, LOST_CHANNEL, CORRECT_LEDGER, MAP_SHORTCUT }

    record State(boolean dryEast, boolean east, Finding finding, boolean settled) {
        State {
            if (finding == null || settled && finding == Finding.OPEN)
                throw new IllegalArgumentException("cannot settle an unseen finding");
        }

        // Real integration supplies these observations from the world, not a client packet.
        Cue inspect(boolean ownedDogAtDryBrick, boolean canSeeDryBrick) {
            if (ownedDogAtDryBrick) return Cue.RETURNING_DOG;
            return canSeeDryBrick ? Cue.DRY_BRICK : Cue.NONE;
        }

        Change use(boolean holdingWhistle, boolean release) {
            if (holdingWhistle || finding != Finding.OPEN) return new Change(this, Effect.BLOCKED);
            if (!release) return new Change(new State(dryEast, !east, finding, false), Effect.PREVIEW);
            boolean wetPaper = dryEast == east;
            Finding found = wetPaper ? Finding.PLAN : Finding.LETTER;
            return new Change(new State(dryEast, east, found, false),
                    wetPaper ? Effect.LOST_SIGNATURE : Effect.LOST_CHANNEL);
        }

        Change handIn() {
            if (finding == Finding.OPEN || settled) return new Change(this, Effect.BLOCKED);
            return new Change(new State(dryEast, east, finding, true),
                    finding == Finding.LETTER ? Effect.CORRECT_LEDGER : Effect.MAP_SHORTCUT);
        }

        CompoundTag save() {
            var nbt = new CompoundTag();
            nbt.putInt("schema", 1);
            nbt.putBoolean("dryEast", dryEast);
            nbt.putBoolean("east", east);
            nbt.putString("finding", finding.name());
            nbt.putBoolean("settled", settled);
            return nbt;
        }

        static State load(CompoundTag nbt) {
            if (nbt == null || nbt.getInt("schema") != 1 || !nbt.contains("dryEast", 1)
                    || !nbt.contains("east", 1) || !nbt.contains("settled", 1))
                throw new IllegalArgumentException("missing or unknown episode");
            return new State(nbt.getBoolean("dryEast"), nbt.getBoolean("east"),
                    Finding.valueOf(nbt.getString("finding")), nbt.getBoolean("settled"));
        }
    }
    record Change(State state, Effect effect) {}

    static State reload(State state) throws IOException {
        Path path = Path.of("trial.nbt");
        NbtIo.write(state.save(), path);
        State restored = State.load(NbtIo.read(path));
        assert state.equals(restored);
        return restored;
    }

    static void geometry() {
        Vec3 eye = new Vec3(.5, 1.62, .5);
        AABB ring = new AABB(0, 9, 0, 1, 9.25, 1);
        var old = Reach.aim(eye, ring.getCenter(), 4.5, ring, List.of());
        assert old.result() == Reach.Result.TOO_FAR;
        AABB lever = new AABB(-2, 1, 3, -1, 2, 4);
        Vec3 feet = new Vec3(-1.5, 0, 6.5);
        Vec3 view = feet.add(0, 1.62, 0);
        AABB player = Reach.body(feet, .60, 1.8);
        AABB dog = Reach.body(feet.add(1, 0, 0), .78, 1.105);
        AABB pillar = new AABB(-2, 0, 5, -1, 4, 6);
        AABB floor = new AABB(-10, -1, -11, 11, 0, 12);
        List<AABB> scene = List.of(floor, dog, ring);
        assert Reach.clear(player, scene) && Reach.clear(dog, List.of(player, lever, floor));
        assert floor.intersects(player.move(0, -.01, 0)) && floor.intersects(dog.move(0, -.01, 0));
        var next = Reach.aim(view, lever.getCenter(), 4.5, lever, scene);
        assert next.result() == Reach.Result.CLEAR;
        assert Reach.aim(view, lever.getCenter(), 4.5, lever, List.of(pillar)).result() == Reach.Result.BLOCKED;
        AABB crossingDog = Reach.body(new Vec3(-1.5, 0, 5.5), .78, 1.105);
        assert Reach.aim(view, lever.getCenter(), 4.5, lever, List.of(crossingDog)).result() == Reach.Result.CLEAR;
        assert Reach.aim(view, new Vec3(4, 2, 5), 4.5, lever, scene).result() == Reach.Result.NO_HIT;
        System.out.printf(Locale.ROOT, "ceiling %.3f %s, post %.3f %s, pillar BLOCKED, off-axis NO_HIT%n",
                old.distance(), old.result(), next.distance(), next.result());
    }

    public static void main(String[] args) throws IOException {
        geometry();
        int changes = 0;
        for (boolean dryEast : new boolean[]{false, true}) {
            for (boolean rotate : new boolean[]{false, true}) {
                State s = new State(dryEast, false, Finding.OPEN, false);
                assert s.handIn().effect == Effect.BLOCKED;
                assert s.inspect(false, false) == Cue.NONE;
                assert s.inspect(false, true) == Cue.DRY_BRICK;
                assert s.inspect(true, true) == Cue.RETURNING_DOG;
                assert s.use(true, true).state.equals(s);
                if (rotate) s = s.use(false, false).state;
                s = reload(s);
                var release = s.use(false, true);
                var received = reload(release.state);
                assert received.use(false, true).effect == Effect.BLOCKED;
                var returnTrip = received.handIn();
                assert returnTrip.effect == (dryEast == rotate ? Effect.MAP_SHORTCUT : Effect.CORRECT_LEDGER);
                assert reload(returnTrip.state).handIn().effect == Effect.BLOCKED;
                System.out.printf("dryEast=%s east=%s %s -> %s -> %s%n",
                        dryEast, rotate, release.effect, received.finding, returnTrip.effect);
                changes++;
            }
        }
        assert changes == 4;
        System.out.println("12 NBT round trips, repeated release and repeated hand-in rejected");
    }
}
