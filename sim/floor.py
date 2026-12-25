from math import log10, tan, radians, floor

from vtkmodules.vtkFiltersSources import vtkPlaneSource
from vtkmodules.vtkRenderingCore import vtkActor, vtkPolyDataMapper


class GridFloor:
    """在 z=0 上绘制世界坐标网格；只覆盖相机能看见的范围。"""

    def __init__(self, renderer):
        plane = vtkPlaneSource()
        plane.SetOrigin(-1, -1, 0)
        plane.SetPoint1(1, -1, 0)
        plane.SetPoint2(-1, 1, 0)
        mapper = vtkPolyDataMapper()
        mapper.SetInputConnection(plane.GetOutputPort())
        self.actor = vtkActor()
        self.actor.SetMapper(mapper)
        self.actor.UseBoundsOff()  # 地板不参与机器人视角适配。
        self.actor.PickableOff()
        prop = self.actor.GetProperty()
        prop.LightingOff()
        prop.SetColor(0.62, 0.73, 0.84)
        prop.SetOpacity(0.50)

        shader = self.actor.GetShaderProperty()
        shader.AddVertexShaderReplacement('//VTK::PositionVC::Dec', True,
            '//VTK::PositionVC::Dec\nout vec2 floorXY;', False)
        shader.AddVertexShaderReplacement('//VTK::PositionVC::Impl', True,
            '//VTK::PositionVC::Impl\nfloorXY = vertexMC.xy;', False)
        # 分别计算主线和细线的像素覆盖率，远处细线先淡出。
        shader.AddFragmentShaderReplacement('//VTK::PositionVC::Dec', True, """
            //VTK::PositionVC::Dec
            in vec2 floorXY;
            float gridCoverage(vec2 cell) {
                vec2 width = max(fwidth(cell), vec2(0.00001));
                vec2 dist = abs(fract(cell + 0.5) - 0.5) / width;
                vec2 lines = (1.0 - smoothstep(vec2(0.0), vec2(1.0), dist))
                           * (1.0 - smoothstep(vec2(0.2), vec2(0.6), width));
                return max(lines.x, lines.y);
            }
        """, False)
        shader.AddFragmentShaderReplacement('//VTK::Light::Impl', True, '''
            //VTK::Light::Impl
            vec2 majorCell = floorXY * floorCells;
            float major = gridCoverage(majorCell);
            float minor = gridCoverage(majorCell * 10.0);
            gl_FragData[0].a *= max(major, 0.40 * minor);
            if (gl_FragData[0].a < 0.005) discard;
        ''', False)
        self.uniforms = shader.GetFragmentCustomUniforms()
        self._fit(renderer)
        renderer.AddActor(self.actor)
        renderer.AddObserver('StartEvent', self._fit)

    def _fit(self, renderer, _event=None):
        camera = renderer.GetActiveCamera()
        x, y, z = camera.GetPosition()
        # VTK 在适配模型或交互后会按模型边界重设裁剪面，地板不在该边界内。
        # 每帧只在必要时扩展范围，不改变模型的取景或相机位置。
        scale = max(camera.GetDistance(), abs(z), 1e-6)
        if camera.GetParallelProjection():
            scale = max(scale, camera.GetParallelScale())
        old_range = camera.GetClippingRange()
        near = min(old_range[0], scale * 0.01)
        far = max(old_range[1], scale * 100)
        if (near, far) != old_range:
            camera.SetClippingRange(near, far)
        aspect = max(1.0, renderer.GetTiledAspectRatio())
        if camera.GetParallelProjection():
            half_height = camera.GetParallelScale()
            far_height = half_height
        else:
            slope = tan(radians(camera.GetViewAngle()) / 2)
            half_height = camera.GetDistance() * slope
            far_height = far * slope
        # 主格随视野按数量级调整，中心吸附到主格，平移时两级网格均不漂移。
        step = 10 ** floor(log10(max(half_height * 2, 1e-12)))
        radius = far + far_height * (1 + aspect) + step
        self.actor.SetPosition(round(x / step) * step, round(y / step) * step, 0)
        self.actor.SetScale(radius, radius, 1)
        self.uniforms.SetUniformf('floorCells', radius / step)
