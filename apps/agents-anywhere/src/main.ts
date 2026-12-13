import { appContext } from "rapp";
import { AaScene } from "./AaScene";

export function main(argv: string[]) {
    return appContext.runScene(AaScene)
}
