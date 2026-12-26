

from hardware_shop.pricing import gst_amount, boxes_needed, round_down_to_five

print("GST:", gst_amount(1000))

print("Boxes needed:", boxes_needed(120, 50))

print("Rounded amount:", round_down_to_five(1237))