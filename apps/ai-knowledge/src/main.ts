import { appContext } from "rapp";
import { KbScene } from "./KbScene";

export function main(argv: string[]) {
    return appContext.runScene(KbScene)
}
