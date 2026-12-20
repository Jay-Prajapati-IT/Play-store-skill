# Play Store asset and text limits

Check Google's current Play Console help if anything here looks off; limits change occasionally.

## Images
| Asset | Spec | Required |
|---|---|---|
| App icon | 512x512 PNG, 32-bit, up to 1 MB | Yes |
| Feature graphic | 1024x500 PNG or JPG, up to 15 MB | Yes |
| Phone screenshots | 2 to 8; PNG or JPG; each side 320-3840 px; long side at most 2x the short side; portrait 9:16 works well (1080x1920) | Yes (at least 2) |
| Tablet 7" / 10" screenshots | same rules, optional | No |
| Promo video | YouTube link, public or unlisted, no ads | No |

## In-app icons (Expo / Android)
| Asset | Spec |
|---|---|
| `icon.png` | 1024x1024, no transparency needed |
| Adaptive foreground | 1024x1024, transparent, logo within the central ~60% safe zone |
| Adaptive background | solid color or 1024x1024 plain image |
| Notification icon | 96x96, white silhouette on transparent, no gray or gradients |
| Splash | logo centered on plain background |

## Text
| Field | Limit |
|---|---|
| Title | 30 characters |
| Short description | 80 characters |
| Full description | 4000 characters |
| Release notes ("What's new") | 500 characters per language |

Count characters before submitting. Hindi and Gujarati count the same way.

## Content rules that cause rejections
- Misleading claims, fake ratings or install numbers, or competitor names in the title.
- Data safety form that does not match what the app really collects (analytics, device IDs, approximate location).
- Finance apps: no guaranteed-gain wording, no buy/sell advice, clear disclaimer.
- Keyword stuffing in the title.
