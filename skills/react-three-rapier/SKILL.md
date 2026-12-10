---
name: react-three-rapier
description: Make 3D physics scenes in the browser with React Three Fiber and react-three-rapier (github.com/pmndrs/react-three-rapier) - falling, bouncing, colliding, stacking, breaking - and record them to video. Use when someone wants a physics animation (dominoes, objects raining down, a tower collapsing, balls in a funnel, logo letters dropping), a playable 3D physics toy, or 3D physics shots inside a Remotion video.
---

# React Three Rapier

Rapier is a fast physics engine (WASM); react-three-rapier wraps it as React components for React Three Fiber.

## Setup

```sh
npm create vite@latest physics-scene -- --template react-ts
cd physics-scene && npm i three @react-three/fiber @react-three/drei @react-three/rapier
```

## Core pattern

```tsx
import { Canvas } from "@react-three/fiber";
import { Physics, RigidBody, CuboidCollider } from "@react-three/rapier";

export default function App() {
  return (
    <Canvas shadows camera={{ position: [0, 4, 10], fov: 45 }}>
      <ambientLight intensity={0.4} /><directionalLight castShadow position={[5, 10, 5]} />
      <Physics gravity={[0, -9.81, 0]}>
        <RigidBody colliders="cuboid" restitution={0.4}>
          <mesh castShadow position={[0, 5, 0]}><boxGeometry /><meshStandardMaterial color="orange" /></mesh>
        </RigidBody>
        <RigidBody type="fixed"><CuboidCollider args={[20, 0.5, 20]} position={[0, -0.5, 0]} /></RigidBody>
      </Physics>
    </Canvas>
  );
}
```

- Bodies: `type="dynamic" | "fixed" | "kinematicPosition"`; `colliders="cuboid" | "ball" | "hull" | "trimesh"`.
- Push things: `ref.current.applyImpulse({x:0,y:5,z:0}, true)`, `setLinvel`, `setAngvel`.
- Many copies: `<InstancedRigidBodies>`. Joints: `useFixedJoint`, `useSphericalJoint`, `useRevoluteJoint`.
- Events: `onCollisionEnter={({other}) => ...}` (sounds, sparks). Debug shapes: `<Physics debug>`.

## Recording to video (repeatable takes)

Physics must be deterministic to record frame by frame: `<Physics timeStep={1/60} paused={...}>` and step it from
the recorder, not from the wall clock. Simplest routes:
1. Remotion: render the Canvas inside a composition and drive the physics step from `useCurrentFrame()`
   (use the Remotion skills for setup and render).
2. Playwright: open the page headless, advance one step per frame, `page.screenshot()` each frame, then
   `ffmpeg -framerate 60 -i f_%05d.png -pix_fmt yuv420p out.mp4`.

Look at stills from the start, middle and end before calling a take done; tune `restitution`, `friction` and
mass until the motion reads clearly.
