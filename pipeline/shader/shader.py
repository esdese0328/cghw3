"""
OpenGL Shaders for rendering 3D Meshes in ModernGL.
"""

SCENE_VERTEX_SHADER = """
#version 330 core

uniform mat4 u_model;
uniform mat4 u_view;
uniform mat4 u_proj;

in vec3 in_position;
in vec3 in_normal;
in vec2 in_uv;

out vec3 v_world_pos;
out vec3 v_normal;
out vec2 v_uv;

void main() {
    // TODO: Transform vertex position and normal to world space
    vec4 world_pos = u_model * vec4(in_position, 1.0);
    v_world_pos = world_pos.xyz;
    v_normal = normalize(mat3(transpose(inverse(u_model))) * in_normal);
    gl_Position = u_proj * u_view * world_pos;

    // TODO: Pass UV coordinates to fragment shader
    v_uv = in_uv;
}
"""

SCENE_FRAGMENT_SHADER = """
#version 330 core

uniform vec3 u_light_pos;
uniform vec3 u_cam_pos;
uniform vec3 u_color;
uniform sampler2D u_texture;
uniform bool u_use_texture;

in vec3 v_world_pos;
in vec3 v_normal;
in vec2 v_uv;

layout(location = 0) out vec4 frag_color;

void main() {
    
    //TODO: implement light direction and normal to continue next step N dot light_direction
    vec3 normal = normalize(v_normal);
    vec3 light_position = length(u_light_pos) > 0.0001 ? u_light_pos : u_cam_pos;
    vec3 light_direction = normalize(light_position - v_world_pos);
    vec3 view_direction = normalize(u_cam_pos - v_world_pos);
    vec3 halfway_direction = normalize(light_direction + view_direction);
    vec3 base_color = u_use_texture ? texture(u_texture, v_uv).rgb : u_color;

    //TODO: ambient
    vec3 ambient = 0.15 * base_color;

    //TODO: diffuse
    float diff = max(dot(normal, light_direction), 0.0);
    vec3 diffuse = diff * base_color;

    //TODO: specular
    float spec = pow(max(dot(normal, halfway_direction), 0.0), 32.0);

    vec3 specular = 0.3 * spec * vec3(1.0);

    //TODO: Set the fragment color
    frag_color = vec4(clamp(ambient + diffuse + specular, 0.0, 1.0), 1.0);
}
"""
