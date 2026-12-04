#!/bin/bash
#SBATCH --job-name=lulseh-sgmrowe
#SBATCH --account=r250127
#SBATCH --mem=100G
#SBATCH --constraint=x64cpu
#SBATCH --ntasks=8
#SBATCH --nodes=1                 # les 8 rangs sur un seul noeud, pas de reseau entre conteneurs a gerer
#SBATCH --time=00:15:00
#SBATCH --output=/scratch_p/%u/tp_test_chp0902/slurm-%j.out
#SBATCH --error=/scratch_p/%u/tp_test_chp0902/slurm-%j.err

# infos pour la preuve dans le .out
echo "JobID=$SLURM_JOB_ID  USER=$USER  NODES=$SLURM_JOB_NODELIST  NTASKS=$SLURM_NTASKS  DATE=$(date --iso-8601=seconds)"

romeo_load_x64cpu_env
export APPTAINER_CACHEDIR=/scratch_p/$USER/.apptainer_cache
mkdir -p /scratch_p/$USER/tp_test_chp0902/output

spack load pmix
spack load apptainer

srun --mpi=pmix_v3 apptainer exec \
    --bind /scratch_p/$USER/tp_test_chp0902/output:/data \
    /scratch_p/$USER/tp_test_chp0902/lulesh-sgmrowe.sif \
    /app/bin/lulesh2.0 -s 20 -i 100

echo "ending: $(date --iso-8601=seconds)"
