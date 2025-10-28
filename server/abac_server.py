from flask import Flask, jsonify, request, current_app
from abac.cache_builder import build_abac_caches
import os


def create_app(config=None):
    app = Flask(__name__)
    # config expected: paths to resources
    cfg = config or {}
    api_routes_file = cfg.get("API_ROUTES_FILE") or os.path.join(os.getcwd(), "resources", "api-routes.json")
    role_mapping_file = cfg.get("ROLE_MAPPING_FILE") or os.path.join(os.getcwd(), "resources", "role-module-access-mappings.json")
    api_permission_groups_file = cfg.get("API_PERMISSION_GROUPS_FILE") or os.path.join(os.getcwd(), "resources", "api-permission-groups.json")

    def load_caches():
        api_perms, role_perms = build_abac_caches(api_routes_file, role_mapping_file, api_permission_groups_file)
        # atomic swap
        app.config["API_PERMISSIONS"] = api_perms
        app.config["ROLE_PERMISSIONS_CACHE"] = role_perms

    load_caches()

    @app.route("/__abac_reload", methods=["POST"])
    def reload_caches():
        load_caches()
        return jsonify({"status": "reloaded"}), 200

    @app.route("/__abac_status", methods=["GET"])
    def status():
        return jsonify({
            "api_permissions_count": len(app.config.get("API_PERMISSIONS", {})),
            "roles_count": len(app.config.get("ROLE_PERMISSIONS_CACHE", {}))
        })

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(port=5002)
