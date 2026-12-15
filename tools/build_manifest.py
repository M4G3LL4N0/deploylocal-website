#!/usr/bin/env python3
"""Build the OMEGA VI machine-readable manifest for all 48 industries.

Statuses are honest as of the recovery baseline (2026-12-14):
- deployed:  PASS   (the public page was recovered from production)
- source:    UNKNOWN (the production source directory was not recoverable)
- captures:  PARTIAL (flagpoles captured; full 48 desktop/mobile pending)
- research/direction/components/assets/automation/finance/score/review: UNKNOWN
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INDUSTRIES = [
    ("hvac", "Home services", "Industrial precision", "Animated system diagram and service planner"),
    ("plumbing", "Home services", "Modern engineering", "Guided service inquiry with technical graphics"),
    ("roofing", "Home services", "Architectural strength", "Before/after projects and inspection scheduler"),
    ("electrical", "Home services", "Energetic technical identity", "Residential/commercial service discovery"),
    ("remodeling", "Home services", "Luxury editorial", "Cinematic project imagery and transformation gallery"),
    ("landscaping", "Home services", "Organic architecture", "Immersive outdoor environments and project planner"),
    ("pest-control", "Home services", "Clean scientific identity", "Treatment discovery and recurring-service scheduler"),
    ("garage-doors", "Home services", "Premium residential", "Interactive door-style configurator"),
    ("pool-services", "Home services", "Resort atmosphere", "Water-inspired motion and maintenance planner"),
    ("locksmith", "Home services", "Precision and reliability", "Straightforward mobile-first service intake"),
    ("handyman", "Home services", "Contemporary craftsmanship", "Interactive project checklist and estimate request"),
    ("appliance-repair", "Home services", "Modern technical clarity", "Appliance and service selection"),
    ("flooring", "Home services", "Material-led interior design", "Interactive material gallery"),
    ("painting", "Home services", "Expressive color identity", "Color exploration and visual comparison"),
    ("architecture", "Home services", "Museum-grade minimalism", "Immersive architectural portfolio"),
    ("commercial-construction", "Professional/commercial", "Industrial architecture", "Capabilities and project discovery"),
    ("solar-installation", "Professional/commercial", "Clean-energy innovation", "Illustrative energy calculator"),
    ("auto-repair", "Automotive", "Industrial automotive editorial", "Vehicle service selection and status demo"),
    ("auto-detailing", "Automotive", "Cinematic motorsport luxury", "Paint comparison with premium photography"),
    ("mobile-mechanics", "Automotive", "Modern functional utility", "Service-area discovery and appointment request"),
    ("towing", "Automotive", "Confident roadside branding", "Safe simulated dispatch"),
    ("cleaning", "Everyday services", "Fresh contemporary lifestyle", "Interactive service estimate"),
    ("moving", "Everyday services", "Energetic and approachable", "Move planner and inventory checklist"),
    ("laundromats", "Everyday services", "Contemporary retro", "Pickup and delivery scheduling"),
    ("pet-grooming", "Everyday services", "Playful boutique", "Pet profiles and grooming bookings"),
    ("dog-training", "Everyday services", "Outdoor lifestyle", "Interactive training program discovery"),
    ("med-spas", "Beauty & lifestyle", "Luxury skincare editorial", "Treatment exploration and consultation requests"),
    ("hair-salons", "Beauty & lifestyle", "Fashion editorial", "Stylist portfolios and service booking"),
    ("barbershops", "Beauty & lifestyle", "Modern heritage", "Individual barber appointment experience"),
    ("nail-salons", "Beauty & lifestyle", "Expressive contemporary beauty", "Filterable design gallery"),
    ("fitness", "Beauty & lifestyle", "Athletic performance", "Class and membership exploration"),
    ("photography", "Beauty & lifestyle", "Fine-art editorial", "Immersive image portfolios and inquiry flow"),
    ("restaurants", "Hospitality", "Cinematic culinary editorial", "Interactive menu and simulated reservations"),
    ("coffee-shops", "Hospitality", "Artisan culture", "Beverage collection and loyalty simulation"),
    ("catering", "Hospitality", "Refined event storytelling", "Menu selection and event planner"),
    ("wedding-venues", "Hospitality", "Romantic cinematic", "Venue exploration and tour scheduling"),
    ("independent-hotels", "Hospitality", "Premium travel", "Room discovery and simulated availability"),
    ("vacation-rentals", "Hospitality", "Destination storytelling", "Property details and guest information"),
    ("real-estate", "Professional/property", "Architectural luxury", "Fictional property discovery and filtering"),
    ("property-management", "Professional/property", "Sophisticated residential technology", "Maintenance request dashboard"),
    ("law-firms", "Professional/property", "Editorial institutional authority", "Practice areas and administrative intake"),
    ("accounting", "Professional/property", "Refined financial credibility", "Service discovery and administrative onboarding"),
    ("dentistry", "Professional/property", "Warm modern healthcare", "Nonclinical appointment requests"),
    ("veterinary-practices", "Professional/property", "Compassionate professional identity", "Administrative pet appointments"),
    ("insurance", "Professional/property", "Restrained financial sophistication", "Coverage inquiry routing"),
    ("staffing", "Professional/property", "Modern professional services", "Employer and candidate information paths"),
    ("retail", "Commerce", "Boutique editorial commerce", "Interactive collections and product discovery"),
    ("e-commerce", "Commerce", "Premium digital commerce", "Simulated catalog, cart and checkout"),
]

FLAGSHIPS = {"remodeling", "hvac", "auto-detailing", "restaurants", "med-spas", "accounting"}

# Recovered from the OMEGA IV Vercel deployment dpl_CzawCcLWXRSkb4RPapuB54zoPtVU.
# These have newer, redesigned source than production, but no creative review
# has been performed on them yet.
RECONSTRUCTED = {"remodeling", "hvac", "auto-detailing", "restaurants", "med-spas",
                 "accounting", "catering", "coffee-shops", "independent-hotels",
                 "property-management", "real-estate", "vacation-rentals", "wedding-venues"}


def main():
    items = []
    for i, (slug, group, thesis, interaction) in enumerate(INDUSTRIES, 1):
        items.append({
            "id": f"{i:02d}",
            "industry": slug,
            "group": group,
            "flagship": slug in FLAGSHIPS,
            "creativeThesis": thesis,
            "suggestedSignatureInteraction": interaction,
            "sourceRevision": None,
            "creativeReferenceUrls": [],
            "artDirection": "UNKNOWN",
            "selectedComponents": [],
            "componentProvenance": "UNKNOWN",
            "visualAssets": [],
            "assetProvenance": "UNKNOWN",
            "websiteRoutes": [f"/industries/{slug}/", f"/examples/{slug}/"],
            "sourceReconstruction": "PARTIAL" if slug in RECONSTRUCTED else "UNKNOWN",
            "desktopScreenshot": "PASS" if slug in FLAGSHIPS else "UNKNOWN",
            "mobileScreenshot": "UNKNOWN",
            "motionScreenshots": "UNKNOWN",
            "interactionTests": "UNKNOWN",
            "accessibility": "UNKNOWN",
            "performance": "UNKNOWN",
            "automationDemo": "UNKNOWN",
            "financialCalculator": "UNKNOWN",
            "portfolioPreview": "PASS",
            "creativeScore": None,
            "reviewerEvidence": "UNKNOWN",
            "requiredCorrections": [],
            "revisionHistory": [],
            "previewDeployment": None,
            "productionRelease": "PASS (deployed baseline recovered; source recovered for 13 redesigned examples)",
            "deployedRecovery": "PASS",
        })

    manifest = {
        "schemaVersion": 1,
        "generatedAt": "2026-12-14",
        "execution": "DEPLOYLOCAL OMEGA VI",
        "workspace": str(ROOT),
        "statusVocabulary": ["PASS", "PARTIAL", "BLOCKED", "UNKNOWN"],
        "recovery": {
            "omegaIVCheckpointArchive": "NOT FOUND on local Mac or the NOAERTH server",
            "reviewerSourceBundle": "NOT FOUND",
            "omegaIVStatusDocs": "NOT FOUND",
            "authoritativePublicArtifact": "https://www.deploylocal.app (recovered into site-recovered/)",
            "recoveredRoutes": 103,
            "deploymentSourceRecovered": "dpl_CzawCcLWXRSkb4RPapuB54zoPtVU - 238 files, 0 failures",
            "recoveredResources": 165,
            "authoritativeVercelProject": "noaerth/deploylocal",
            "knownGitRepositories": [
                "https://github.com/M4G3LL4N0/deploylocal-website",
                "https://github.com/M4G3LL4N0/deploylocal",
            ],
        },
        "summary": {
            "total": len(items),
            "flagships": sum(1 for x in items if x["flagship"]),
            "pass": sum(1 for x in items if x["productionRelease"].startswith("PASS")),
            "partial": sum(1 for x in items if x["sourceReconstruction"] == "PARTIAL"),
            "blocked": 0,
            "unknownSourceReconstruction": sum(1 for x in items if x["sourceReconstruction"] == "UNKNOWN"),
        },
        "industries": items,
    }
    out = os.path.join(ROOT, "docs", "omega", "DEPLOYLOCAL_OMEGA_VI_TASKS.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")
    print(f"wrote {out} ({len(items)} industries)")


if __name__ == "__main__":
    main()
