/* Schwarzschild null geodesics, thin emitting disk. Writes scene-linear RGBA floats. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define PI 3.14159265358979323846
#define WIDTH 1440
#define HEIGHT 960
#define SAMPLES 2

typedef struct { double x, y, z; } Vec;
typedef struct { double r, g, b; } RGB;
static double smooth(double a, double b, double x) {
    double t = fmin(1, fmax(0, (x-a)/(b-a)));
    return t*t*(3-2*t);
}
static double hash(int x, int y) {
    uint32_t h = (uint32_t)x * 0x9e3779b9u ^ (uint32_t)y * 0x85ebca6bu;
    h ^= h >> 16; h *= 0x7feb352du; h ^= h >> 15; h *= 0x846ca68bu; h ^= h >> 16;
    return h / 4294967295.0;
}
static double noise(double x, double y) {
    int ix = (int)floor(x), iy = (int)floor(y);
    double a = smooth(0,1,x-ix), b = smooth(0,1,y-iy);
    double p = hash(ix,iy)*(1-a) + hash(ix+1,iy)*a;
    double q = hash(ix,iy+1)*(1-a) + hash(ix+1,iy+1)*a;
    return p*(1-b)+q*b;
}
static double gas(double x, double y, double r, double sourced_phi, double blur) {
    /* Sheared turbulence, with no single set of concentric stripes. */
    double phi = sourced_phi + 1.88*log(r/6.0);
    double p = cos(phi), q = sin(phi);
    double spiral = noise(p*6.5 + r*.18,q*6.5 - r*.31);
    double clumps = noise(x*1.05 + 13,y*1.05 - 16);
    double eddy = noise(x*.71-2, y*.71+8) - .5;
    double detail = noise(r*4.6 + p*18 + 2*eddy,q*19 + r*.53);
    double strands = noise(r*14.4 + 6.4*noise(p*9,q*9) + 4*eddy,p*27 + q*25);
    return pow(.25 + .80*spiral + .27*clumps + blur*(.34*detail + .24*strands), 2.75);
}
static RGB ray(double px, double py) {
    /* Camera is 11 degrees above the disk, rolled clockwise by 13 degrees. */
    const double elevation=.195, roll=.226;
    RGB rgb = {0,0,0};
    double sx=px*cos(roll)-py*sin(roll), sy=px*sin(roll)+py*cos(roll);
    double b=hypot(sx,sy);
    if (b < .04) return rgb;
    Vec n={0,-cos(elevation),sin(elevation)};
    Vec e={sx/b,sy*sin(elevation)/b,sy*cos(elevation)/b};
    double encounter=atan2(-n.z,e.z);
    while (encounter<0) encounter+=PI;
    double lambda=-e.x*cos(elevation)*b;
    double u=0, v=1/b, a=0, pass=1;
    const double h=.025;
    for (int j=0; j<440; ++j) {
        double step = fmin(h, encounter-a);
        if (step>0) {
            /* Midpoint integration of u'' + u = 3u², u = 1/r, with M = 1. */
            double mid_u=u+step*v*.5;
            double mid_v=v+step*(3*u*u-u)*.5;
            u+=step*mid_v;
            v+=step*(3*mid_u*mid_u-mid_u);
            a+=step;
        }
        if (u<0 || u>.495) break; /* escaped or captured */
        if (a+1e-10 < encounter) continue;
        if (u>0) {
            double r=1/u;
            if (r>4.8 && r<25.5) {
                double phi_s=sin(a), phi_c=cos(a);
                double x=r*e.x*phi_s, y=r*(n.y*phi_c + e.y*phi_s);
                double shift=sqrt(1-3/r)/(1-lambda/pow(r,1.5));
                double inner=smooth(4.8,7.8,r), outer=1-smooth(13.0,23.8,r);
                double flux=4.8 * inner * outer * pow(7.0/r,2.6) * pow(shift,3.05);
                flux*=pass * (a<PI ? 1 : .70) * gas(x,y,r,atan2(y,x), a<PI ? 1 : .75);
                double hot=smooth(.40,1.30,shift*(.45+.62*pow(7/r,.73)));
                rgb.r+=flux;
                rgb.g+=flux*(.17+.65*hot);
                rgb.b+=flux*(.035+.60*hot*hot);
                pass*=1-.90*inner*outer;
                if (pass<.07) break;
            }
        }
        encounter+=PI;
    }
    return rgb;
}
int main(int argc, char **argv) {
    if (argc!=2) { fputs("Usage: trace_black_hole output.rgba\n",stderr); return 1; }
    FILE *out=fopen(argv[1],"wb");
    if (!out) { perror(argv[1]); return 1; }
    float row[WIDTH*4];
    for (int y=0;y<HEIGHT;y++) {
        for (int x=0;x<WIDTH;x++) {
            RGB c={0,0,0};
            for (int i=0;i<SAMPLES;i++) for (int j=0;j<SAMPLES;j++) {
                double px=((x+(i+.5)/SAMPLES)/WIDTH-.5)*46.0;
                double py=((y+(j+.5)/SAMPLES)/WIDTH-(double)HEIGHT/WIDTH*.53)*46.0;
                RGB r=ray(px,py);
                c.r+=r.r; c.g+=r.g; c.b+=r.b;
            }
            row[x*4]=(float)(c.r/(SAMPLES*SAMPLES));
            row[x*4+1]=(float)(c.g/(SAMPLES*SAMPLES));
            row[x*4+2]=(float)(c.b/(SAMPLES*SAMPLES));
            row[x*4+3]=1;
        }
        if (fwrite(row,sizeof(float),WIDTH*4,out)!=WIDTH*4) { perror("write"); fclose(out); return 1; }
    }
    return fclose(out)!=0;
}
