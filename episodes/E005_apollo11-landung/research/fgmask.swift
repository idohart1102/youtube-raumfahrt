import Foundation
import Vision
import CoreImage
import CoreImage.CIFilterBuiltins
import ImageIO
import UniformTypeIdentifiers
// fgmask <in> <out.png> : tách chủ thể nổi bật (VNGenerateForegroundInstanceMaskRequest), ghi PNG nền trong suốt
let a = CommandLine.arguments
let url = URL(fileURLWithPath: a[1])
guard let ci = CIImage(contentsOf: url) else { print("không đọc được ảnh"); exit(1) }
let h = VNImageRequestHandler(ciImage: ci)
let r = VNGenerateForegroundInstanceMaskRequest()
do { try h.perform([r]) } catch { print("lỗi Vision: \(error)"); exit(1) }
guard let obs = r.results?.first else { print("không thấy chủ thể"); exit(2) }
print("số chủ thể:", obs.allInstances.count)
let buf = try obs.generateMaskedImage(ofInstances: obs.allInstances, from: h, croppedToInstancesExtent: true)
let out = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
try ctx.writePNGRepresentation(of: out, to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
print("ok", out.extent.size)
