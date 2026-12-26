import {Composition} from 'remotion';
import {Video} from './Video';
// voz.mp3 dura 43,912 s -> 1318 fotogramas a 30 fps
export const Root = () => (
  <Composition id="Video" component={Video} width={1080} height={1920} fps={30} durationInFrames={Math.ceil(43.911837 * 30)} />
);
