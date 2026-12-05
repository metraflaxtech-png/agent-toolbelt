---
name: dockerfile-review
description: Review Dockerfiles and container build configuration for security, reproducibility, image size and reliable runtime behavior. Use before merging container changes or when asked to harden or optimize an image.
---

# Dockerfile review

## Steps

1. **Read the build context.** Inspect all Dockerfiles, compose/build configuration, .dockerignore, entrypoint scripts and CI build commands. Identify the build target and runtime requirements before suggesting changes.
2. **Check base images.** Prefer maintained, minimal images appropriate to the application. Check whether tags are mutable and whether the project pins versions or digests consistently. Do not recommend distroless or Alpine blindly if required libraries, certificates, shells or debugging tools would break.
3. **Check build stages and cache use.** Look for multi-stage builds where build tools are not needed at runtime, stable dependency manifests copied before frequently changing source, and unnecessary cache invalidation. Preserve reproducibility and required build artifacts.
4. **Check secrets and build inputs.** Flag credentials in ARG, ENV, copied files or image layers. Recommend BuildKit secret mounts or the project's established secret mechanism. Check .dockerignore excludes .git, local environments, credentials and unnecessary build output.
5. **Check runtime privileges.** Verify the process runs as a non-root user where feasible, writable paths are explicit, capabilities are limited and filesystem permissions match the app. Do not break required ports or volume ownership.
6. **Check process behavior.** Ensure the application receives termination signals (use exec-form ENTRYPOINT/CMD or a justified init), handles shutdown, and exposes a health check only when a meaningful check exists.
7. **Check supply-chain and reproducibility.** Review package installation for pinned or locked dependencies, verify checksums/signatures where the project does so, and avoid unverified remote scripts. Distinguish practical risks from stylistic preferences.
8. **Validate.** Run the project's build and relevant container tests if available. Inspect image size and effective user/configuration when possible. Never claim a build works if it was not run.

## Output

Report findings by severity with Dockerfile line, risk, evidence and a minimal fix. Separate security issues from size/caching suggestions. End with build/test commands run and any platform-specific behavior not verified.
