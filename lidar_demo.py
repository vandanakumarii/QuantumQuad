# Basic LiDAR Point Cloud Processing Example
# Requires: pip install open3d

import open3d as o3d

# Load a sample point cloud (replace with actual LiDAR file)
# You can get sample .pcd files from Open3D example datasets
pcd = o3d.io.read_point_cloud(o3d.data.PCDPointCloud().path)

# Display point cloud
o3d.visualization.draw_geometries([pcd])

# Downsample the point cloud
down_pcd = pcd.voxel_down_sample(voxel_size=0.05)

# Estimate normals for better surface analysis
down_pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))

# Save processed point cloud
o3d.io.write_point_cloud("processed_point_cloud.pcd", down_pcd)
print("Processed LiDAR point cloud saved as processed_point_cloud.pcd")
