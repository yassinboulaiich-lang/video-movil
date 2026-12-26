import {Composition, Still} from 'remotion';
import {Video} from './Video';
import {EstiloA} from './estilos/A';
import {EstiloB} from './estilos/B';
import {Cine} from './cine/Cine';
import {EstiloC} from './estilos/C';
// voz.mp3 dura 43,912 s -> 1318 fotogramas a 30 fps
export const Root = () => (
  <>
    <Composition id="Video" component={Video} width={1080} height={1920} fps={30} durationInFrames={Math.ceil(43.911837 * 30)} />
    <Still id="EstiloA" component={EstiloA} width={1080} height={1920} />
    <Still id="EstiloB" component={EstiloB} width={1080} height={1920} />
    <Still id="EstiloC" component={EstiloC} width={1080} height={1920} />
    <Composition id="Cine" component={Cine} width={1080} height={1920} fps={30} durationInFrames={Math.ceil(43.911837 * 30)} />
  </>
);
