import {Config} from '@remotion/cli/config';
Config.setPublicDir('./public');
Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(95);
Config.setCrf(18);
Config.setConcurrency(4);
