package com.pineapple.workstation;

import com.mojang.logging.LogUtils;
import net.neoforged.fml.common.Mod;
import org.slf4j.Logger;
import net.neoforged.bus.api.IEventBus;
import com.pineapple.workstation.content.PetHabitat;
import com.pineapple.workstation.gameplay.PineappleDog;
import com.pineapple.workstation.gameplay.CommandWhistle;

/** Register the companion and the reed-bank expedition on the same bus. */
@Mod(PineappleWorkstation.ID)
public final class PineappleWorkstation {
    public static final String ID = "pineapple_workstation";
    private static final Logger LOG = LogUtils.getLogger();

    public PineappleWorkstation(IEventBus modBus) {
        PetHabitat.register(modBus);
        com.pineapple.workstation.reed.ReedSite.register(modBus);
        CommandWhistle.register(modBus);
        PineappleDog.register();
        LOG.info("Pineapple Workstation ready: Minecraft Java 1.21.1 / NeoForge 21.1.269");
    }
}
