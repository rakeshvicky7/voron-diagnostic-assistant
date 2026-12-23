# dev  (fmea=fmea_voron_reference, dev=43, held=101, parts=31, modes=67, symptoms=106)
## Prior weighting (reliable answers, no error)
prior=m5: right first after 0..3 checks = [20, 28, 32, 35] / 43
prior=rank: right first after 0..3 checks = [24, 30, 32, 34] / 43
prior=mix: right first after 0..3 checks = [25, 29, 31, 36] / 43
chosen prior = mix
## History strength (leave-one-out on dev)
beta=0.0: dev first 36/43
beta=0.25: dev first 35/43
beta=0.5: dev first 33/43
beta=1.0: dev first 31/43
chosen beta = 0.0
