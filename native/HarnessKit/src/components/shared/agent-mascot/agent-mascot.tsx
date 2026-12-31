// Modified for the Windows workstation edition. See NOTICE.md.
import {agentDisplayName} from "@/lib/types";

// Original artwork is reserved by its owner. Render plain agent initials.
export function AgentMascot({name,size=48}: {name:string;size?:number;animated?:boolean;clicked?:boolean}) {
  const label=agentDisplayName(name);
  return <span aria-hidden="true" title={label}
    className="inline-flex shrink-0 select-none items-center justify-center rounded-md bg-primary/10 font-semibold text-primary"
    style={{width:size,height:size,fontSize:Math.max(9,size*.41)}}>{label.slice(0,2)}</span>
}
