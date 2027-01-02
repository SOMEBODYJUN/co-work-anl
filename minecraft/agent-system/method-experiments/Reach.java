import java.util.Collection;
import java.util.Optional;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

/** A geometric veto for a proposed player action. Use local coordinates in blocks.
 * Supply actual collision/selection boxes, not a mesh's visual extents.
 * A clear ray is necessary but not sufficient for an accepted in-game interaction. */
public final class Reach {
    private Reach() {}

    enum Result { CLEAR, NO_HIT, TOO_FAR, BLOCKED }
    record Aim(Result result, double distance) {}

    static AABB body(Vec3 feet, double width, double height) {
        double radius = width * 0.5;
        return new AABB(feet.x-radius, feet.y, feet.z-radius,
                        feet.x+radius, feet.y+height, feet.z+radius);
    }

    static boolean clear(AABB body, Collection<AABB> solids) {
        return solids.stream().noneMatch(body::intersects);
    }

    static Aim aim(Vec3 eye, Vec3 towards, double reach, AABB target, Collection<AABB> occluders) {
        if (!(reach > 0) || !Double.isFinite(reach)) throw new IllegalArgumentException("reach");
        Optional<Vec3> hit = target.clip(eye, towards);
        if (hit.isEmpty()) return new Aim(Result.NO_HIT, Double.NaN);
        Vec3 point = hit.get();
        double distance = eye.distanceTo(point);
        if (distance > reach) return new Aim(Result.TOO_FAR, distance);
        for (AABB box : occluders) {
            if (box.contains(eye) || box.clip(eye, point).isPresent())
                return new Aim(Result.BLOCKED, distance);
        }
        return new Aim(Result.CLEAR, distance);
    }
}
