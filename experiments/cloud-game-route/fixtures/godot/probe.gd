extends SceneTree
var frames := 0
var finishing := false
var actor: CharacterBody3D
func box(parent: Node3D, position: Vector3, size: Vector3, color: Color, collide: bool = true):
 var mesh := MeshInstance3D.new()
 var shape := BoxMesh.new()
 shape.size = size
 mesh.mesh = shape
 var material := StandardMaterial3D.new()
 material.albedo_color = color
 mesh.material_override = material
 mesh.position = position
 parent.add_child(mesh)
 if collide:
  var body := StaticBody3D.new()
  body.position = position
  var collider := CollisionShape3D.new()
  var physical := BoxShape3D.new()
  physical.size = size
  collider.shape = physical
  body.add_child(collider)
  parent.add_child(body)
func _initialize():
 var world := Node3D.new()
 root.add_child(world)
 box(world, Vector3(0,-0.1,0), Vector3(9,0.2,7), Color(0.65,0.56,0.38))
 box(world, Vector3(1.8,1.25,0), Vector3(0.5,2.5,4), Color(0.3,0.4,0.5))
 box(world, Vector3(-1,0.4,-1.7), Vector3(1.6,0.8,0.6), Color(0.25,0.5,0.4))
 var camera := Camera3D.new()
 world.add_child(camera)
 camera.projection = Camera3D.PROJECTION_ORTHOGONAL
 camera.size = 9
 camera.look_at_from_position(Vector3(6,5,8), Vector3(0,0.4,0))
 camera.current = true
 var light := DirectionalLight3D.new()
 light.rotation_degrees = Vector3(-50,-30,0)
 light.shadow_enabled = true
 world.add_child(light)
 var environment := WorldEnvironment.new()
 environment.environment = Environment.new()
 environment.environment.background_mode = Environment.BG_COLOR
 environment.environment.background_color = Color(0.4,0.5,0.65)
 environment.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
 environment.environment.ambient_light_color = Color(0.7,0.75,0.85)
 environment.environment.ambient_light_energy = 0.6
 world.add_child(environment)
 actor = CharacterBody3D.new()
 actor.position = Vector3(-2,0.7,0)
 var mesh := MeshInstance3D.new()
 var capsule := CapsuleMesh.new()
 capsule.radius = 0.3
 capsule.height = 1.4
 mesh.mesh = capsule
 var material := StandardMaterial3D.new()
 material.albedo_color = Color(0.85,0.4,0.15)
 mesh.material_override = material
 actor.add_child(mesh)
 var collider := CollisionShape3D.new()
 var shape := CapsuleShape3D.new()
 shape.radius = 0.3
 shape.height = 1.4
 collider.shape = shape
 actor.add_child(collider)
 world.add_child(actor)
func _physics_process(_delta):
 if finishing: return false
 frames += 1
 actor.velocity = Vector3(2,-2,0)
 actor.move_and_slide()
 if frames >= 160:
  finishing = true
  finish()
 return false
func finish():
 await RenderingServer.frame_post_draw
 var image := root.get_texture().get_image()
 var output := ProjectSettings.globalize_path("res://../evidence/godot-3d.png")
 var saved := image.save_png(output)
 var passed := actor.position.x > 1.0 and actor.position.x < 1.31 and saved == OK
 var report := {"engine": Engine.get_version_info().string, "renderer": RenderingServer.get_video_adapter_name(), "physicsFrames": frames, "positionX": actor.position.x, "collisionStoppedActor": passed, "imageWidth": image.get_width(), "imageHeight": image.get_height(), "renderedScreenshot": saved == OK}
 var file := FileAccess.open("res://../evidence/godot-runtime.json", FileAccess.WRITE)
 file.store_string(JSON.stringify(report, "  "))
 print(JSON.stringify(report))
 quit(0 if passed else 1)
