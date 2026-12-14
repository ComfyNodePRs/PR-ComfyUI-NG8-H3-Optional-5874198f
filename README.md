# NG8 H3 Optional

Automatically switch between text-to-video and reference-to-video
generation within a single MiniMax H3 ComfyUI workflow.

No placeholder images or manual bypassing required.

## Included Nodes

### NG8 Optional H3 References

- Supports zero through eight reference images.
- Splits image batches into individual reference outputs.
- Returns None for unused reference slots.
- Preserves reference image order.
- Replaces ImageFromBatch and ImageBatchUnpack chains.

### NG8 Text-only Resolution

- Automatically selects resolution based on image availability.
- Configurable text-to-video dimensions.
- Default text-only resolution of 1344 x 768.
- Uses supplied reference dimensions when images are present.
- Lazy evaluation of reference dimensions.

## Installation

Install through ComfyUI Manager or clone this repository
into your ComfyUI custom_nodes directory.

    git clone https://github.com/Network-Guy8/ComfyUI-NG8-H3-Optional.git

Restart ComfyUI.

## Usage

Find both nodes under NG8 > H3.

Connect the optional image batch to both nodes.

Connect the individual reference outputs to the MiniMax H3
Reference to Video image inputs in sequence.

Connect your resolution calculator to ref_width and ref_height.

Connect the resulting width and height outputs to MiniMax H3.

The upstream image loader must support empty inputs.

## Requirements

- ComfyUI
- MiniMax H3 compatible workflow
- No additional Python dependencies

## License

MIT License

Copyright (c) 2026 Network-Guy8