import React from "react";
import { Composition } from "remotion";
import { McPreview, McPreviewDefaults } from "./minecraft/McPreview";
import { McShort, McShortDefaults, mcShortMetadata } from "./minecraft/McShort";

// McPreview: one still of a staged set (npm run mc -- mc-preview <set>.voxel.json).
// McShort:   a whole short. base = the staged folder with plan.json + direction.json + voice.wav; its sets are the
//            sibling folders (public/mc-preview/<story>/<set>/world.json). Duration comes from plan.json.
// Add one <Composition> per story, like McDemo.
export const Root: React.FC = () => (
  <>
    <Composition id="McPreview" component={McPreview} durationInFrames={60} fps={30} width={1080} height={1920} defaultProps={{ ...McPreviewDefaults, dir: "mc-preview/demo/demo-yard", camera: "wide" }} />
    <Composition id="McDemo" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/demo/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="ThePlayerWhoBoxedEveryoneIn" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/the-player-who-boxed-everyone-in/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="WhyYourBrainForgetsWhenYouEnterARoom" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/why-your-brain-forgets-when-you-enter-a-room/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownEveryPromiseTurnsYouToGlass" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-every-promise-turns-you-to-glass/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownEveryKidGotANameTagMineStayedBlank" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-every-kid-got-a-name-tag-mine-stayed-blank/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="ThePlayerWhoNeverLoggedOff" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/the-player-who-never-logged-off/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownEveryLieGrowsAFlower" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-every-lie-grows-a-flower/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownEveryKidGotALitLantern" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-every-kid-got-a-lit-lantern/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownUnderTheMountainIHidACatInMyHouse" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-under-the-mountain-i-hid-a-cat-in-my-house/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownIRanFromTheSun" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-i-ran-from-the-sun/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownNobodyThrewAnythingAway" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-nobody-threw-anything-away/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
  </>
);
