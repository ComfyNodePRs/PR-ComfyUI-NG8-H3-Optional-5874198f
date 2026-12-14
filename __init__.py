"""Optional H3 references and lazy text-only canvas sizing. MIT."""
def count(images):
    return 0 if images is None else images.shape[0]

class References:
    CATEGORY = "NG8/H3"
    FUNCTION = "split"
    RETURN_TYPES = ("IMAGE",) * 8
    RETURN_NAMES = tuple(f"ref_{i+1}" for i in range(8))

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}, "optional": {"images": ("IMAGE",)}}

    def split(self, images=None):
        n = count(images)
        if n > 8:
            raise ValueError("Select at most eight H3 references.")
        return tuple(images[i:i+1] if i < n else None for i in range(8))

class Canvas:
    CATEGORY = "NG8/H3"
    FUNCTION = "size"
    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {
            "text_width": ("INT", {"default":1344,"min":256,"max":2048,"step":32}),
            "text_height": ("INT", {"default":768,"min":256,"max":2048,"step":32})},
            "optional": {"images": ("IMAGE",),
             "ref_width": ("INT", {"lazy":True,"forceInput":True}),
             "ref_height": ("INT", {"lazy":True,"forceInput":True})}}

    def check_lazy_status(self, images=None, **kwargs):
        return [key for key in ("ref_width","ref_height") if kwargs.get(key) is None] if count(images) else []

    def size(self, text_width, text_height, images=None, ref_width=None, ref_height=None):
        if not count(images):
            return text_width,text_height
        if ref_width is None or ref_height is None:
            raise ValueError("Connect both H3 resolution outputs for reference mode.")
        return ref_width,ref_height

NODE_CLASS_MAPPINGS = {"NG8H3Refs8": References, "NG8H3Canvas": Canvas}
NODE_DISPLAY_NAME_MAPPINGS = {"NG8H3Refs8":"NG8 Optional H3 References", "NG8H3Canvas":"NG8 Text-only Resolution"}
