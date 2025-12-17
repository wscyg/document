/**
 * Cyberpunk-themed fragment shader for matrix visualization
 * Features: Neon glow, holographic materials, dynamic lighting
 */

precision highp float;

// Varying inputs from vertex shader
varying vec3 vWorldPosition;
varying vec3 vViewPosition;
varying vec3 vNormal;
varying vec2 vUv;
varying vec4 vInstanceColor;
varying float vInstanceValue;
varying float vInstanceGlow;
varying float vDistanceToCamera;
varying float vFogFactor;
varying float vPulse;
varying float vWave;
varying vec3 vDataFlow;

// Lighting uniforms
uniform vec3 u_lightPosition;
uniform vec3 u_lightColor;
uniform float u_lightIntensity;
uniform vec3 u_ambientColor;

// Material uniforms
uniform vec3 u_primaryColor;
uniform vec3 u_secondaryColor;
uniform vec3 u_accentColor;
uniform float u_metalness;
uniform float u_roughness;
uniform float u_emissiveIntensity;

// Animation uniforms
uniform float u_time;
uniform vec2 u_mouse;
uniform bool u_showHologram;

// Fog uniforms
uniform vec3 u_fogColor;
uniform float u_fogNear;
uniform float u_fogFar;

// Cyberpunk effects uniforms
uniform bool u_enableGlitch;
uniform float u_glitchIntensity;
uniform bool u_enableScanlines;
uniform float u_scanlineSpeed;
uniform bool u_enableNoise;

// Utility functions
vec3 getNeonColor(float value, float glow) {
    // Create neon color based on value and glow
    vec3 baseColor = mix(u_primaryColor, u_secondaryColor, value);
    vec3 neonColor = mix(baseColor, u_accentColor, glow);
    return neonColor;
}

float calculateGlow(vec3 normal, vec3 viewDir, float intensity) {
    // Rim lighting for holographic effect
    float rim = 1.0 - max(0.0, dot(normal, viewDir));
    return pow(rim, 2.0) * intensity;
}

vec3 calculateLighting(vec3 normal, vec3 viewDir, vec3 lightDir, vec3 baseColor) {
    // Phong lighting model with cyberpunk enhancements
    float NdotL = max(0.0, dot(normal, lightDir));
    float NdotV = max(0.0, dot(normal, viewDir));
    
    // Diffuse
    vec3 diffuse = baseColor * NdotL;
    
    // Specular with metallic reflection
    vec3 halfVector = normalize(lightDir + viewDir);
    float NdotH = max(0.0, dot(normal, halfVector));
    float specularPower = mix(32.0, 256.0, u_metalness);
    float specular = pow(NdotH, specularPower);
    vec3 specularColor = mix(vec3(1.0), baseColor, u_metalness) * specular;
    
    // Fresnel effect
    float fresnel = pow(1.0 - NdotV, 5.0);
    vec3 fresnelColor = mix(specularColor, vec3(1.0), fresnel * u_metalness);
    
    return diffuse + fresnelColor * u_lightIntensity;
}

vec3 applyHolographicEffect(vec3 color, float alpha) {
    // Create holographic shimmer effect
    float shimmer = sin(vWorldPosition.x * 10.0 + u_time * 3.0) * 
                   sin(vWorldPosition.z * 8.0 + u_time * 2.5) * 0.1 + 0.9;
    
    // Add iridescent color shift
    float hueShift = sin(u_time * 0.5) * 0.1;
    vec3 hologramColor = color;
    hologramColor.r += hueShift;
    hologramColor.g += hueShift * 0.5;
    hologramColor.b -= hueShift;
    
    return hologramColor * shimmer;
}

float generateNoise(vec2 coord) {
    // Simple noise function for grain effect
    return fract(sin(dot(coord, vec2(12.9898, 78.233))) * 43758.5453);
}

vec3 applyGlitchEffect(vec3 color) {
    if (!u_enableGlitch || u_glitchIntensity <= 0.0) return color;
    
    // Digital glitch distortion
    float glitchFactor = step(0.98, sin(u_time * 20.0 + vWorldPosition.x * 50.0));
    vec3 glitchedColor = color;
    
    if (glitchFactor > 0.0) {
        // Color channel separation
        glitchedColor.r = color.r + sin(u_time * 30.0) * u_glitchIntensity * 0.1;
        glitchedColor.g = color.g;
        glitchedColor.b = color.b - cos(u_time * 25.0) * u_glitchIntensity * 0.1;
        
        // Random brightness spikes
        float spike = generateNoise(vUv + u_time * 10.0) * u_glitchIntensity;
        glitchedColor += spike * 0.5;
    }
    
    return glitchedColor;
}

vec3 applyScanlines(vec3 color) {
    if (!u_enableScanlines) return color;
    
    float scanline = sin((vWorldPosition.y + u_time * u_scanlineSpeed) * 100.0) * 0.1 + 0.9;
    return color * scanline;
}

void main() {
    // Calculate view direction
    vec3 viewDir = normalize(-vViewPosition);
    vec3 normal = normalize(vNormal);
    
    // Light direction
    vec3 lightDir = normalize(u_lightPosition - vWorldPosition);
    
    // Base neon color
    vec3 neonColor = getNeonColor(vInstanceValue, vInstanceGlow);
    
    // Add pulsing animation to color
    neonColor += vec3(vPulse * 0.2) * vInstanceGlow;
    
    // Calculate lighting
    vec3 litColor = calculateLighting(normal, viewDir, lightDir, neonColor);
    
    // Add ambient lighting
    litColor += u_ambientColor * 0.3;
    
    // Rim glow effect
    float rimGlow = calculateGlow(normal, viewDir, vInstanceGlow * 2.0);
    vec3 rimColor = u_accentColor * rimGlow;
    litColor += rimColor;
    
    // Data flow visualization
    if (length(vDataFlow) > 0.01) {
        vec3 flowColor = u_accentColor * sin(u_time * 5.0 + length(vDataFlow) * 10.0);
        litColor = mix(litColor, flowColor, 0.3);
    }
    
    // Mouse interaction highlight
    vec3 mouseWorldPos = vec3(u_mouse.x, 0.0, u_mouse.y);
    float mouseDistance = length(vWorldPosition.xz - mouseWorldPos);
    float mouseInfluence = 1.0 - clamp(mouseDistance / 10.0, 0.0, 1.0);
    
    if (mouseInfluence > 0.1) {
        vec3 highlightColor = u_secondaryColor * mouseInfluence * 0.5;
        litColor += highlightColor;
    }
    
    // Apply holographic effect
    if (u_showHologram) {
        litColor = applyHolographicEffect(litColor, 1.0);
    }
    
    // Add emissive glow
    vec3 emissive = neonColor * u_emissiveIntensity * vInstanceGlow;
    litColor += emissive;
    
    // Apply cyberpunk effects
    litColor = applyGlitchEffect(litColor);
    litColor = applyScanlines(litColor);
    
    // Add noise for grain effect
    if (u_enableNoise) {
        float noise = generateNoise(vUv + u_time * 0.1) * 0.05;
        litColor += vec3(noise);
    }
    
    // Apply fog
    vec3 finalColor = mix(litColor, u_fogColor, vFogFactor);
    
    // Calculate alpha for transparency effects
    float alpha = 1.0;
    
    // Holographic transparency
    if (u_showHologram) {
        alpha = 0.8 + sin(u_time * 2.0 + vWorldPosition.y * 0.5) * 0.2;
    }
    
    // Distance-based alpha for LOD
    if (vDistanceToCamera > 50.0) {
        alpha *= max(0.2, 1.0 - (vDistanceToCamera - 50.0) / 50.0);
    }
    
    // Glow contribution to alpha
    alpha += vInstanceGlow * 0.3;
    alpha = clamp(alpha, 0.1, 1.0);
    
    // Output final color
    gl_FragColor = vec4(finalColor, alpha);
    
    // HDR tone mapping for bright neon colors
    gl_FragColor.rgb = gl_FragColor.rgb / (gl_FragColor.rgb + vec3(1.0));
    
    // Gamma correction
    gl_FragColor.rgb = pow(gl_FragColor.rgb, vec3(1.0/2.2));
}