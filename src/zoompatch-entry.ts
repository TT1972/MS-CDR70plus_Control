import { ZoomPatch, EffectSettings } from "<zoom-explorer>/src/ZoomPatch.js";
import { setLogLevel, LogLevel } from "<zoom-explorer>/src/Logger.js";
(globalThis as any).ZP = { ZoomPatch, EffectSettings, setLogLevel, LogLevel };
