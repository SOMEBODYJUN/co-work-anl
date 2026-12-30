import { invoke } from "@tauri-apps/api/core";
import { useEffect, useRef } from "react";
import { mountCards } from "./cards.mjs";

export default function PersonalProxy() {
  const container = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (container.current) {
      return mountCards(container.current, () => invoke("personal_proxy_catalog"));
    }
  }, []);
  return <div ref={container} />;
}
