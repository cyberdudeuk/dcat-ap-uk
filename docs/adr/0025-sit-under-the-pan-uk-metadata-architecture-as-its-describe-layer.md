# ADR 0025: Sit under the pan-UK metadata architecture as its describe layer

Status: Accepted

## Context

Open register O-14 found two specifications of the same profile: this one and the first version of the future pan-UK metadata architecture, which used another name, base version, namespace and set of extensions. The owner then weighed four options on 6 December 2026: merge the architecture into this repository, move this repository inside the architecture, keep both with the architecture as an umbrella over separate components, or retire the architecture.

## Decision

Keep both. The architecture becomes the umbrella over layers of standards (describe, identify, exchange, trust, govern, prove); DCAT-AP-UK is its describe layer and stays the only specification of the profile, with its own versions, releases, validator and namespace. The architecture adopted this profile's name, base, namespace, extensions and validator in its release 1.1.0 (5 December 2026) and reads its facts about the profile from this repository at build time.

## Consequences

O-14 is closed. Each standard keeps its own endorsement route; the umbrella is not endorsed as a standard. Discovery is described as querying boundary interfaces, with harvesting where a portal needs an index (layer L4). A visible link up to the umbrella waits until it is published (O-29).

<!-- Generated from content/portal.yaml by tools/build.py. Edit there. -->
