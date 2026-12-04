import os

author = os.environ.get('USER')

Stage0 += comment('Stage 0 - Build : compilation de LULESH 2.0 avec OpenMPI')
Stage0 += baseimage(image='ubuntu:22.04', _as='build')

Stage0 += apt_get(ospackages=['build-essential', 'g++', 'make', 'git', 'ca-certificates', 'openmpi-bin', 'libopenmpi-dev'])

Stage0 += shell(commands=[
    'git clone --depth 1 https://github.com/LLNL/LULESH.git /src/LULESH',
    'cd /src/LULESH',
    'make -j"$(nproc)" CXX="mpicxx -DUSE_MPI=1"',
    'mkdir -p /app/bin',
    'cp lulesh2.0 /app/bin/lulesh2.0',
])

# Deployment
Stage1 += baseimage(image='ubuntu:22.04', _as='runtime')
Stage1 += apt_get(ospackages=['libopenmpi3', 'openmpi-bin', 'libgomp1'])
Stage1 += copy(_from='build', src='/app/bin/lulesh2.0', dest='/app/bin/lulesh2.0')

Stage1 += environment(variables={
    'PATH': '/app/bin:$PATH',
    'OMPI_ALLOW_RUN_AS_ROOT': '1',          # problemes de root sur ma machine c'est toujours super
    'OMPI_ALLOW_RUN_AS_ROOT_CONFIRM': '1',
})

Stage1 += label(metadata={
    'org.opencontainers.image.title': 'hpc-lulesh',
    'org.opencontainers.image.version': 'v1.0-{}'.format(author),
    'org.opencontainers.image.authors': author,
    'org.opencontainers.image.source': 'https://github.com/LLNL/LULESH',
})

# entrypoint = le binaire a lancer a chaque fois, cmd = juste les args du binaire en question par defaut (-s 10 -i 10)
# si on passe des args au run (docker run [...] -s 12) ca remplace la cmd mais l'entrypoint reste.
Stage1 += raw(docker='ENTRYPOINT ["/app/bin/lulesh2.0"]')
Stage1 += raw(docker='CMD ["-s", "10", "-i", "10"]')
