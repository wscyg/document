/**
 * Cyberpunk-themed vertex shader for matrix visualization
 * Features: Isometric projection, holographic effects, data flow animation
 */

// Attributes from geometry
attribute vec3 position;
attribute vec3 normal;
attribute vec2 uv;

// Instance attributes (for instanced rendering)
attribute vec3 instancePosition;
attribute vec3 instanceScale;
attribute vec4 instanceColor;
attribute float instanceValue;
attribute float instanceGlow;

// Uniforms
uniform mat4 modelMatrix;
uniform mat4 viewMatrix;
uniform mat4 projectionMatrix;
uniform mat3 normalMatrix;

// Animation uniforms
uniform float u_time;
uniform float u_animationSpeed;
uniform vec2 u_mouse;
uniform float u_glowIntensity;

// Matrix data uniforms
uniform float u_maxValue;
uniform float u_minValue;
uniform bool u_showDataFlow;
uniform float u_dataFlowSpeed;

// Camera uniforms
uniform vec3 u_cameraPosition;
uniform float u_fogNear;
uniform float u_fogFar;

// Varying outputs to fragment shader
varying vec3 vWorldPosition;
varying vec3 vViewPosition;
varying vec3 vNormal;
varying vec2 vUv;
varying vec4 vInstanceColor;
varying float vInstanceValue;
varying float vInstanceGlow;
varying float vDistanceToCamera;
varying float vFogFactor;

// Animation varyings
varying float vPulse;
varying float vWave;
varying vec3 vDataFlow;

// Utility functions
vec3 applyIsometricProjection(vec3 pos) {
    // Apply slight isometric transformation for 2.5D effect
    mat3 isoMatrix = mat3(
        1.0, 0.0, 0.0,
        0.5, 0.866, 0.0,
        0.0, 0.5, 1.0
    );
    return isoMatrix * pos;
}

float calculatePulse(float time, float frequency, vec3 worldPos) {
    float distance = length(worldPos.xz);
    return 0.5 + 0.5 * sin(time * frequency + distance * 0.1);
}

vec3 calculateDataFlow(vec3 worldPos, float time) {
    // Create flowing data stream effect
    float flowX = sin(worldPos.z * 0.05 + time * u_dataFlowSpeed) * 0.1;
    float flowZ = cos(worldPos.x * 0.05 + time * u_dataFlowSpeed) * 0.1;
    return vec3(flowX, 0.0, flowZ);
}

float calculateFog(float distance) {
    return clamp((distance - u_fogNear) / (u_fogFar - u_fogNear), 0.0, 1.0);
}

void main() {
    // Calculate instance-specific transformations
    vec3 transformedPosition = position * instanceScale + instancePosition;
    
    // Apply isometric projection for 2.5D effect
    vec3 isoPosition = applyIsometricProjection(transformedPosition);
    
    // Calculate animated height based on matrix value
    float normalizedValue = (instanceValue - u_minValue) / (u_maxValue - u_minValue);
    float animatedHeight = 1.0 + normalizedValue * 2.0;
    
    // Add pulse animation
    vPulse = calculatePulse(u_time, 2.0, isoPosition);
    animatedHeight += vPulse * 0.2 * instanceGlow;
    
    // Apply height transformation
    isoPosition.y *= animatedHeight;
    
    // Add wave effect for large matrices
    vWave = sin(isoPosition.x * 0.1 + u_time * 1.5) * 0.1 + 
            cos(isoPosition.z * 0.1 + u_time * 1.2) * 0.1;
    isoPosition.y += vWave * instanceGlow * 0.5;
    
    // Data flow effect
    if (u_showDataFlow) {
        vDataFlow = calculateDataFlow(isoPosition, u_time);
        isoPosition += vDataFlow * instanceGlow;
    }
    
    // Transform to world space
    vec4 worldPosition = modelMatrix * vec4(isoPosition, 1.0);
    vWorldPosition = worldPosition.xyz;
    
    // Transform to view space
    vec4 viewPosition = viewMatrix * worldPosition;
    vViewPosition = viewPosition.xyz;
    
    // Calculate distance to camera for fog and LOD
    vDistanceToCamera = length(u_cameraPosition - vWorldPosition);
    vFogFactor = calculateFog(vDistanceToCamera);
    
    // Transform normal
    vNormal = normalize(normalMatrix * normal);
    
    // Pass through texture coordinates
    vUv = uv;
    
    // Pass through instance attributes
    vInstanceColor = instanceColor;
    vInstanceValue = instanceValue;
    vInstanceGlow = instanceGlow * u_glowIntensity;
    
    // Mouse interaction effect
    vec3 mouseWorldPos = vec3(u_mouse.x, 0.0, u_mouse.y);
    float mouseDistance = length(vWorldPosition.xz - mouseWorldPos);
    float mouseInfluence = 1.0 - clamp(mouseDistance / 10.0, 0.0, 1.0);
    
    // Apply mouse influence to position
    if (mouseInfluence > 0.1) {
        vec3 mouseOffset = normalize(vWorldPosition - vec3(mouseWorldPos.x, vWorldPosition.y, mouseWorldPos.y));
        isoPosition += mouseOffset * mouseInfluence * 0.5 * instanceGlow;
    }
    
    // Final position transformation
    gl_Position = projectionMatrix * viewMatrix * modelMatrix * vec4(isoPosition, 1.0);
    
    // Apply vertex displacement for cyberpunk glitch effect
    if (instanceGlow > 0.8) {
        float glitchOffset = sin(u_time * 10.0 + gl_Position.x * 100.0) * 0.002;
        gl_Position.x += glitchOffset;
    }
}