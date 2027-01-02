package com.pineapple.workstation;

import com.mojang.logging.LogUtils;
import net.neoforged.fml.common.Mod;
import org.slf4j.Logger;

/** Minimal integration point. Game content is deliberately left for the next phase. */
@Mod(PineappleWorkstation.ID)
public final class PineappleWorkstation {
    public static final String ID = "pineapple_workstation";
    private static final Logger LOG = LogUtils.getLogger();

    public PineappleWorkstation() {
        LOG.info("Pineapple Workstation ready: Minecraft Java 1.21.1 / NeoForge 21.1.269");
    }
}
