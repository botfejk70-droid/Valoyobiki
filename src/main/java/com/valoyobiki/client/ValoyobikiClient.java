package com.valoyobiki.client;

import com.valoyobiki.ModItems;
import com.valoyobiki.Valoyobiki;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.BlockEntityWithoutLevelRenderer;
import net.minecraft.client.resources.model.ModelResourceLocation;
import net.minecraft.resources.ResourceLocation;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.client.event.ModelEvent;
import net.neoforged.neoforge.client.extensions.common.IClientItemExtensions;
import net.neoforged.neoforge.client.extensions.common.RegisterClientExtensionsEvent;

/** Client-only entry point (never loaded on a dedicated server). */
@Mod(value = Valoyobiki.MODID, dist = Dist.CLIENT)
public class ValoyobikiClient {

    public static final ModelResourceLocation HEAD = part("item/valoyobiki_head");
    public static final ModelResourceLocation HANDLE_A = part("item/valoyobiki_handle_a");
    public static final ModelResourceLocation HANDLE_B = part("item/valoyobiki_handle_b");

    private static ModelResourceLocation part(String path) {
        return ModelResourceLocation.standalone(ResourceLocation.fromNamespaceAndPath(Valoyobiki.MODID, path));
    }

    public ValoyobikiClient(IEventBus modEventBus) {
        modEventBus.addListener(ValoyobikiClient::registerPartModels);
        modEventBus.addListener(ValoyobikiClient::registerClientExtensions);
    }

    /** Load the three part models (head + two handles) so the renderer can animate them separately. */
    private static void registerPartModels(ModelEvent.RegisterAdditional event) {
        event.register(HEAD);
        event.register(HANDLE_A);
        event.register(HANDLE_B);
    }

    private static void registerClientExtensions(RegisterClientExtensionsEvent event) {
        event.registerItem(new IClientItemExtensions() {
            private ValoyobikiRenderer renderer;

            @Override
            public BlockEntityWithoutLevelRenderer getCustomRenderer() {
                if (renderer == null) {
                    Minecraft mc = Minecraft.getInstance();
                    renderer = new ValoyobikiRenderer(mc.getBlockEntityRenderDispatcher(), mc.getEntityModelSet());
                }
                return renderer;
            }
        }, ModItems.VALOYOBIKI.get());
    }
}
